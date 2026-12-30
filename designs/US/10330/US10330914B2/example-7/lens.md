# Stereo endoscope objective, 8 elements, 0.412 mm, f/2.204

- lens: US10330914B2/example-7
- source: US10330914B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.412
- f_number: 2.204
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective by Olympus from the patent "Stereoscopic imaging optical system
assembly, stereoscopic imaging apparatus, and endoscope". It has 8 elements with 1 aspheric surface.
The focal length is 0.412 mm at f/2.204, with a half field of 70 degrees. It is one half of a stereo
pair; a group shared by both halves moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Image: the last surface, plane.

| position | focal length | F-number | half field (deg) | object distance | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 0.412 | 2.204 | 70 | 33 | 0.303 | 0.546 |
| 2 | not given | 2.204 | 70 | 10 | 0.291 | 0.558 |
| 3 | not given | 2.204 | 70 | 0 | 0.1 | 0.749 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.4 | 1.883 / 40.7 |  |
| 2 | even asphere | 0.84 | 1.196 | air | asphere |
| 3 | sphere | 5.944 | 0.6 | 1.9229 / 18.9 |  |
| 4 | sphere | -8.831 | 1.773 | air |  |
| 5 | sphere | -1.584 | 0.4 | 1.883 / 40.7 |  |
| 6 | sphere | 1.025 | 0.8 | 1.633 / 31.4 |  |
| 7 | sphere | -1.316 | 0.1 | air |  |
| 8 | sphere | infinity | 0.233 | air | stop |
| 9 | sphere | 3.699 | 0.4 | 1.9229 / 18.9 |  |
| 10 | sphere | 1.137 | 0.8 | 1.883 / 40.7 |  |
| 11 | sphere | -2.44 | 0 | air |  |
| 12 | coordinate break |  | 0 |  | to the axis of the shared rear group |
| 13 | sphere | infinity | 0.15 | air |  |
| 14 | sphere | -10.48 | 0.4 | 1.6938 / 36.2 |  |
| 15 | sphere | 3.843 | 0 | air |  |
| 16 | sphere | infinity | d16 | air |  |
| 17 | sphere | 3.644 | 1.2 | 1.883 / 40.7 |  |
| 18 | sphere | -12.577 | d18 | air |  |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | 0.5 | 1.5163 / 64.1 | plane plate |
| 21 | sphere | infinity | 0.1 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1.0098 | 2.3338E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 1 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.412 | mm | 0.00206 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two equal objectives side by side with parallel axes, and behind them one group
  shared by both. The table gives one objective; the axis of the shared group is 1 mm beside its
  axis.
- The table prints 2.049 mm of air behind surface 18, a plane without glass. With it the picture
  would fall 2.03 mm before the image plane at all three distances. Without it the picture is sharp
  at the image plane at all three distances and the focal length is the printed one. So 0 is used
  here.
- The printed focal length belongs to the farthest object.
- The patent prints an image height of 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
