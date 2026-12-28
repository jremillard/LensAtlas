# Infrared lens, 4 elements, 1.98 mm, f/2.65

- lens: US10768394B2/embodiment-6
- source: US10768394B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.98
- f_number: 2.65
- half_field_deg: 32
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.98 mm at f/2.65, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.761 | 0.188 | 1.536 / 56.1 | element 1, asphere |
| 2 | -0.808 | -0.098 | air | asphere |
| 3 | infinity | 0.292 | air | stop |
| 4 | 1.295 | 0.379 | 1.535 / 56 | element 2, asphere |
| 5 | 1.722 | 0.845 | air | asphere |
| 6 | -205.339 | 0.854 | 1.535 / 56 | element 3, asphere |
| 7 | -0.678 | 0.53 | air | asphere |
| 8 | -0.422 | 0.636 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.585 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.99617 | 4.0368E-01 | -4.1534E+00 | 1.8467E+01 | -3.8675E+01 | 0 | 0 | 0 |
| 2 | 1.54 | 4.7145E-01 | 3.9394E-01 | 1.3699E+00 | 3.3852E+01 | 0 | 0 | 0 |
| 4 | -0.79376 | -8.3974E-01 | 1.1862E+00 | -8.1308E+00 | 3.0162E+01 | -4.1773E+01 | 0 | 0 |
| 5 | -0.32271 | -7.6711E-01 | 1.0603E+00 | -7.5189E+00 | 2.653E+01 | -4.3925E+01 | 2.6208E+01 | 0 |
| 6 | -99 | -1.4974E-01 | -7.8681E-01 | 2.401E+00 | -4.5235E+00 | 3.7649E+00 | -9.5684E-01 | 0 |
| 7 | -1.1029 | 3.3158E-01 | -8.7435E-01 | 1.1076E+00 | -5.5435E-01 | -2.4296E-01 | 2.6674E-01 | 0 |
| 8 | -2.4038 | 1.9315E-01 | -1.0786E+00 | 2.5757E+00 | -2.8155E+00 | 1.4601E+00 | -2.9147E-01 | 0 |
| 9 | -2.2404 | 2.8737E-01 | -7.5416E-01 | 6.7568E-01 | -2.5164E-02 | -3.4224E-01 | 2.0577E-01 | -3.7666E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 60.62 | mm | 0.485 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.45 | mm | 0.0596 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated 61.6625): weak meniscus, radius rounding (61.66 vs
  60.62).
