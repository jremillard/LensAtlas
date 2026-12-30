# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US5299065A/embodiment-2
- source: US5299065A
- example: Table 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Objective with large aperture ratio".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7, behind the large air space in the middle, as is usual
  for this form (double Gauss). No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9598 | 0.1107 | 1.7725 / 49.6 | element 1 |
| 2 | 2.0161 | 0.0111 | air |  |
| 3 | 0.5312 | 0.1752 | 1.7725 / 49.6 | element 2 |
| 4 | 1.646 | 0.0657 | air |  |
| 5 | 8.8543 | 0.037 | 1.76182 / 26.6 | element 3 |
| 6 | 0.3811 | 0.2893 | air |  |
| 7 | 0.6781 | 0.2672 | 1.7725 / 49.6 | element 4 |
| 8 | -0.5887 | 0.0667 | 1.76182 / 26.6 | element 5 |
| 9 | -0.796 | 0.0741 | air |  |
| 10 | -0.5571 | 0.037 | 1.5927 / 35.5 | element 6 |
| 11 | 1.1014 | 0.0111 | air |  |
| 12 | 0.7155 | 0.0926 | 1.7725 / 49.6 | element 7 |
| 13 | 1.7552 | 0.218 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.218 | mm | 0.002 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
