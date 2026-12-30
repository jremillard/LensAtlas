# Camera lens, 8 elements, 198.018 mm, f/2

- lens: US3915547A/fig-1
- source: US3915547A
- example: Table of FIG. 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 198.018
- f_number: 2
- half_field_deg: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by The United States of America as represented by the Secretary of the Army from the
patent "Objective lens system". It has 8 elements with spherical surfaces only. The focal length is
198.018 mm at f/2, with a half field of 3.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.7662 | 17.399 | 1.60729 / 56.7 | element 1 |
| 2 | -186.7662 | 5.1816 | 1.61328 / 44.3 | element 2 |
| 3 | infinity | 9.6266 | air |  |
| 4 | 186.7662 | 17.399 | 1.60729 / 56.7 | element 3 |
| 5 | -186.7662 | 5.1816 | 1.61328 / 44.3 | element 4 |
| 6 | 60.0202 | 22.1996 | 1.60729 / 56.7 | element 5 |
| 7 | infinity | 4.9022 | air |  |
| 8 | -186.7662 | 5.1816 | 1.61328 / 44.3 | element 6 |
| 9 | 186.7662 | 29.6926 | air |  |
| 10 | 211.0232 | 18.542 | 1.60729 / 56.7 | element 7 |
| 11 | -186.7662 | 108.966 | air |  |
| 12 | -39.624 | 1.9812 | 1.72 / 29.3 | element 8 |
| 13 | -60.0202 | 7.493 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 198.018 | mm | 0.792 | printed | Table of FIG. 1 in text.md |
| bf | paraxial focus from the last surface |  | 7.493 | mm | 1.188108 | printed | Table of FIG. 1 in text.md |
| f_a | focal length of the first doublet (1, 2) | surfaces 1 to 3 | 310.49 | mm | 0.62 | printed | text.md, below the table |
| f_b | focal length of the triplet (3, 4, 5) | surfaces 4 to 7 | 319.964 | mm | 0.64 | printed | text.md, below the table |
| f_c | focal length of the lens 6 | surfaces 8 to 9 | -151.46 | mm | 0.3 | printed | text.md, below the table |
| f_d | focal length of the lens 7 | surfaces 10 to 11 | 166.065 | mm | 0.33 | printed | text.md, below the table |
| f_e | focal length of the lens 8 | surfaces 12 to 13 | -168.808 | mm | 0.34 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths in inches; here they are multiplied by 25.4. The printed focal length
  is 7.796 inches.
- The image falls on the flat photocathode of an image intensifier. The patent names the field as
  "in excess of approximately 7°" and the colors as 0.45 to 1.0 micron.
- The clear diameters are printed; no separate diaphragm is named.
- The table was read by an AI from the text of the patent and traced before it was taken.
