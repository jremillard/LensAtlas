# Endoscope objective, 6 elements, 0.888 mm, f/8.26

- lens: US12372772B2/example-2
- source: US12372772B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.888
- f_number: 8.26
- half_field_deg: 79.2
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective optical system for
endoscope and endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.888
mm at f/8.26, with a half field of 79.2 degrees.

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
| 2 | 1.175 | 0.56 | air |  |
| 3 | infinity | 0.35 | 2.001 / 29.13 |  |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0.3 | 1.91082 / 35.25 | element 2 |
| 6 | 0.953 | 1.23 | 1.69895 / 30.13 | element 3 |
| 7 | -1.709 | 0.66 | air |  |
| 8 | infinity | 0.035 | air | stop |
| 9 | infinity | 0.96 | 1.43875 / 94.66 | element 4 |
| 10 | -1.25 | 0.1 | air |  |
| 11 | -3.841 | 0.65 | 1.83481 / 42.72 | element 5 |
| 12 | -0.778 | 0.3 | 2.00069 / 25.46 | element 6 |
| 13 | -1.818 | 0.3977 | air |  |
| 14 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 15 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 16 | infinity | 0.4 | 1.47144 / 65.41 |  |
| 17 | infinity | 0.017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.888 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.228 | mm | 0.00891 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 35.25, not 32.25. The patent prints
  32.25. Of 381 patents in LensAtlas with this index, 378 print an Abbe number within 0.25 of 35.25.
  The focus for blue and red light (486 and 656 nm) then differs by 0.18 % of the focal length
  instead of 0.47 %.
