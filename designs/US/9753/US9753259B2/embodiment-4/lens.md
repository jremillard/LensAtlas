# Wide-angle lens, 6 elements, 2.46 mm, f/1.6

- lens: US9753259B2/embodiment-4
- source: US9753259B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 1.6
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 2.46 mm at f/1.6,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 561.8807 | 1.781331 | 1.497 / 81.61 | element 1 |
| 2 | 7.47121 | 1.351266 | air |  |
| 3 | 11.11563 | 2.699904 | 1.565 / 54.5 | element 2, asphere |
| 4 | 2.78934 | 3.099904 | air | asphere |
| 5 | 13.82223 | 9.974673 | 2.00272 / 19.32 | element 3 |
| 6 | 11.10334 | 0.28217 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 6.91461 | 1.422216 | 1.565 / 58 | element 4, asphere |
| 9 | -9.34498 | 0.05 | air | asphere |
| 10 | 5.71659 | 2.221029 | 1.497 / 81.61 | element 5, asphere |
| 11 | -11.3103 | 2.649626 | air | asphere |
| 12 | 13.86023 | 3.038935 | 1.65 / 21.4 | element 6, asphere |
| 13 | 42.57531 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.028959 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.895753 | -6.872493E-04 | -5.713381E-05 | -4.922138E-07 | 4.37928E-08 |
| 4 | -0.5305419 | -5.196963E-04 | -9.126514E-05 | 7.401893E-06 | -1.324272E-06 |
| 8 | 1.287252 | 4.118629E-04 | -1.136292E-05 | -2.276806E-06 | 9.598033E-08 |
| 9 | -0.07238133 | 8.346616E-05 | 3.769059E-06 | -9.982125E-07 | 7.401288E-08 |
| 10 | -1.102549 | -3.694356E-04 | -6.297694E-05 | 2.259523E-06 | -4.631574E-07 |
| 11 | -0.03507269 | -3.892551E-04 | 4.799095E-05 | 8.167494E-06 | -3.644669E-07 |
| 12 | 0.08157804 | 0.002276216 | 1.211605E-04 | -4.236754E-07 | 3.715526E-07 |
| 13 | -16.79229 | 0.001527674 | 6.710888E-05 | -4.237391E-06 | 4.259586E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.2173 | mm | 0.122 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.4418 | mm | 0.0595 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 65.9907 | mm | 0.528 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.24079 | mm | 0.0579 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.96895 | mm | 0.0638 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 30.0923 | mm | 0.241 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 70 deg | 4 | mm | 0.08 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants.
- The aspheric data of this embodiment do not agree with its own inflection-point and arc-length
  tables, so off-axis drawings are unreliable.
- **Doubtful value** `f_element3` (calculated 67.2711): printed 65.9907 fits an index at 555 nm, the
  listed indices are d-line (67.27).
- **Doubtful value** `f_element6` (calculated 30.3505): printed 30.0923 fits an index at 555 nm, the
  listed indices are d-line (30.35).
- **Doubtful value** `ih` (calculated 2.2192): printed HOI is 4.0 (30/7.5) but the printed
  prescription puts the chief ray at 70 degrees at 2.22.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- K is used as printed. The formula of the patent has (1 + K), and the other embodiments prove it.
  Rays don't focus well on the axis with the printed table, so one or two of its aspheric numbers
  must be misprinted. Which ones could not be proven.
