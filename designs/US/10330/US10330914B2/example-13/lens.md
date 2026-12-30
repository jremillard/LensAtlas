# Stereo endoscope objective, 12 elements, 0.817 mm, f/1.474

- lens: US10330914B2/example-13
- source: US10330914B2
- example: Example 13, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.817
- f_number: 1.474
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective by Olympus from the patent "Stereoscopic imaging optical system
assembly, stereoscopic imaging apparatus, and endoscope". It has 12 elements with 1 aspheric
surface. The focal length is 0.817 mm at f/1.474, with a half field of 70 degrees. It is one half of
a stereo pair; a group shared by both halves moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Image: the last surface, plane.

| position | focal length | F-number | half field (deg) | object distance | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 0.817 | 1.474 | 70 | 88.33 | 0.533 | 0.2 |
| 2 | not given | 1.474 | 70 | 41.67 | 0.304 | 0.429 |
| 3 | not given | 1.474 | 70 | 25 | 0.05 | 0.683 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.883 / 40.7 |  |
| 2 | conic | 1.232 | 1.542 | air | asphere |
| 3 | sphere | 10.745 | 0.4 | 1.883 / 40.7 |  |
| 4 | sphere | 1.978 | 1.5 | 1.9229 / 18.9 |  |
| 5 | sphere | -8.755 | 0.05 | air |  |
| 6 | sphere | 5.086 | 0.6 | 1.5174 / 52.4 |  |
| 7 | sphere | 75.034 | 0.05 | air |  |
| 8 | sphere | 3.689 | 1 | 1.4875 / 70.2 |  |
| 9 | sphere | -1.998 | 0.4 | 1.9229 / 18.9 |  |
| 10 | sphere | 5.108 | 0.05 | air |  |
| 11 | sphere | infinity | 0.18 | air | stop |
| 12 | sphere | -7.317 | 0.6 | 1.883 / 40.7 |  |
| 13 | sphere | -2.848 | 0.05 | air |  |
| 14 | sphere | 8.261 | 0.4 | 1.9229 / 18.9 |  |
| 15 | sphere | 2.533 | 1.3 | 1.6398 / 34.5 |  |
| 16 | sphere | -3.967 | 0.05 | air |  |
| 17 | sphere | 3.484 | 1 | 1.883 / 40.7 |  |
| 18 | sphere | -17.964 | 0 | air |  |
| 19 | coordinate break |  | 0 |  | to the axis of the shared rear group |
| 20 | sphere | infinity | d20 | air |  |
| 21 | sphere | infinity | 0.4 | 1.883 / 40.7 |  |
| 22 | sphere | 36.987 | d22 | air |  |
| 23 | sphere | 30.471 | 0.5 | 1.883 / 40.7 |  |
| 24 | sphere | infinity | 0.1 | air |  |
| 25 | sphere | infinity | 0.5 | 1.5163 / 64.1 | plane plate |
| 26 | sphere | infinity | 0.1 | air |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.92269 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 19 | 2.25 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.817 | mm | 0.00409 | printed | table of conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two equal objectives side by side with parallel axes, and behind them one group
  shared by both. The table gives one objective; the axis of the shared group is 2.25 mm beside its
  axis.
- The table of this example has only the surfaces from 19 on; the ones before are those of Example
  10, as the drawings and the text say. The shift of the axis is printed for Example 10 only.
- The list of conditions gives the focal length of this example as 0.817 mm.
- The table prints 0.100 mm between surface 18 and the plane surface 19 (table of the patent). With
  it the picture falls 0.1 mm before the image plane at all three distances, in examples 10, 12 and
  13 alike; in examples 11 and 14 it falls on it. So this space seems to be counted twice, and 0 is
  used here.
- The printed focal length belongs to the farthest object.
- **Doubtful values:** the radii 36.987 and 30.471 of the two moving lenses are those of Example 11
  and probably repeated by mistake. The list of conditions prints a focal length of -111.459 mm for
  this group; the table gives 190.7 mm. In Examples 10 to 12 and 14 the table gives the printed one.
  With these radii the picture moves by 0.046 mm between the farthest and the nearest object, in the
  other examples by less than 0.01 mm. The right radii are not printed, so the table is kept.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
