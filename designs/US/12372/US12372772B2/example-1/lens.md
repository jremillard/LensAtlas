# Endoscope objective, 6 elements, 0.892 mm, f/8.13

- lens: US12372772B2/example-1
- source: US12372772B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.892
- f_number: 8.13
- half_field_deg: 79.2
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective optical system for
endoscope and endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.892
mm at f/8.13, with a half field of 79.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299 / 40.78 | element 1 |
| 2 | 1.1757 | 0.58 | air |  |
| 3 | infinity | 0.35 | 2.001 / 29.13 |  |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0.33 | 1.91082 / 35.25 | element 2 |
| 6 | 0.8922 | 1.23 | 1.69895 / 30.13 | element 3 |
| 7 | -1.6608 | 0.645 | air |  |
| 8 | infinity | 0.035 | air | stop |
| 9 | infinity | 0.89 | 1.43875 / 94.66 | element 4 |
| 10 | -1.2133 | 0.1 | air |  |
| 11 | -3.8959 | 0.63 | 1.83481 / 42.72 | element 5 |
| 12 | -0.7768 | 0.35 | 2.00069 / 25.46 | element 6 |
| 13 | -1.9004 | 0.4003 | air |  |
| 14 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 15 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 16 | infinity | 0.4 | 1.47144 / 65.41 |  |
| 17 | infinity | 0.0181 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.892 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.232 | mm | 0.00893 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 35.25, not 32.25. The patent prints
  32.25. Of 381 patents in LensAtlas with this index, 378 print an Abbe number within 0.25 of 35.25.
  The focus for blue and red light (486 and 656 nm) then differs by 0.12 % of the focal length
  instead of 0.6 %.
