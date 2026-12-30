# Stereo endoscope objective, 7 elements, 0.423 mm, f/2.566

- lens: US10330914B2/example-6
- source: US10330914B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.423
- f_number: 2.566
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective by Olympus from the patent "Stereoscopic imaging optical system
assembly, stereoscopic imaging apparatus, and endoscope". It has 7 elements with 1 aspheric surface.
The focal length is 0.423 mm at f/2.566, with a half field of 70 degrees. It is one half of a stereo
pair; a group shared by both halves moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Aperture: see the table.
- Half field: see the table.
- Image: the last surface, plane.

| position | focal length | F-number | half field (deg) | object distance | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 0.423 | 2.566 | 70 | 33 | 0.155 | 0.256 |
| 2 | not given | 2.566 | 70 | 16 | 0.129 | 0.282 |
| 3 | not given | 2.566 | 70 | 10 | 0.102 | 0.309 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.4 | 1.883 / 40.7 |  |
| 2 | even asphere | 0.611 | 2.445 | air | asphere |
| 3 | sphere | 6.597 | 0.4 | 1.804 / 46.6 |  |
| 4 | sphere | 1.473 | 0.8 | 1.8081 / 22.8 |  |
| 5 | sphere | -7.655 | 0.845 | air |  |
| 6 | sphere | infinity | 0.1 | air | stop |
| 7 | sphere | 2.036 | 0.4 | 1.9229 / 18.9 |  |
| 8 | sphere | 0.746 | 0.8 | 1.804 / 46.6 |  |
| 9 | sphere | -3.412 | 0 | air |  |
| 10 | coordinate break |  | 0 |  | to the axis of the shared rear group |
| 11 | sphere | infinity | d11 | air |  |
| 12 | sphere | -26.019 | 0.6 | 1.883 / 40.7 |  |
| 13 | sphere | -10 | d13 | air |  |
| 14 | sphere | -4.69 | 0.6 | 1.9229 / 18.9 |  |
| 15 | sphere | -5.194 | 0.1 | air |  |
| 16 | sphere | infinity | 1 | 1.5163 / 64.1 | plane plate |
| 17 | sphere | infinity | 0.1 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.67809 | -1.1758E-01 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 1 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.423 | mm | 0.00212 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two equal objectives side by side with parallel axes, and behind them one group
  shared by both. The table gives one objective; the axis of the shared group is 1 mm beside its
  axis.
- The printed focal length belongs to the farthest object.
- The patent prints an image height of 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
