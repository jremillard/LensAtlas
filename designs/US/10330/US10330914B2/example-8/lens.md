# Stereo endoscope objective, 8 elements, 0.867 mm, f/2.185

- lens: US10330914B2/example-8
- source: US10330914B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.867
- f_number: 2.185
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective by Olympus from the patent "Stereoscopic imaging optical system
assembly, stereoscopic imaging apparatus, and endoscope". It has 8 elements with 2 aspheric
surfaces. The focal length is 0.867 mm at f/2.185, with a half field of 45 degrees. It is one half
of a stereo pair; a group shared by both halves moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image: the last surface, plane.

| position | focal length | F-number | half field (deg) | object distance | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 0.867 | 2.185 | 45 | 62.5 | 0.125 | 0.755 |
| 2 | not given | 2.185 | 45 | 18.75 | 0.637 | 0.243 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1.864 | 0.5 | 1.883 / 40.7 | asphere |
| 2 | even asphere | 1.446 | 0.231 | air | asphere |
| 3 | sphere | 3.513 | 0.75 | 1.9229 / 18.9 |  |
| 4 | sphere | -3.835 | 4.081 | air |  |
| 5 | sphere | infinity | 0.125 | air | stop |
| 6 | sphere | -32.785 | 0.375 | 1.9229 / 18.9 |  |
| 7 | sphere | 1.65 | 0.75 | 1.883 / 40.7 |  |
| 8 | sphere | -4.644 | 0.063 | air |  |
| 9 | sphere | 3.688 | 0.625 | 1.9229 / 18.9 |  |
| 10 | sphere | -28.33 | 0.188 | air |  |
| 11 | coordinate break |  | 0 |  | to the axis of the shared rear group |
| 12 | sphere | infinity | 0 | air |  |
| 13 | sphere | -54.603 | 0.75 | 1.9229 / 18.9 |  |
| 14 | sphere | -71.025 | d14 | air |  |
| 15 | sphere | 18.604 | 0.75 | 1.618 / 63.3 |  |
| 16 | sphere | 6.554 | d16 | air |  |
| 17 | sphere | 6.696 | 0.75 | 1.883 / 40.7 |  |
| 18 | sphere | 20.976 | 0.152 | air |  |
| 19 | sphere | infinity | 0.5 | 1.5163 / 64.1 | plane plate |
| 20 | sphere | infinity | 0.05 | air |  |
| 21 | sphere | infinity | 0 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.5065E-01 | -4.7179E-02 | 0 |
| 2 | -15.475 | 4.2102E-01 | -3.183E-01 | 7.7613E-02 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 11 | 1.875 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.867 | mm | 0.00434 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two equal objectives side by side with parallel axes, and behind them one group
  shared by both. The table gives one objective; the axis of the shared group is 1.875 mm beside its
  axis.
- The printed focal length belongs to the farthest object.
- The patent prints an image height of 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
