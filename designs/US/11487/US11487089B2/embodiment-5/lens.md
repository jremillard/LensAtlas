# Miniature camera lens, 5 elements, 3.04 mm, f/2.25

- lens: US11487089B2/embodiment-5
- source: US11487089B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.04
- f_number: 2.25
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.25, with a
half field of 42.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.233 | air | stop |
| 2 | 1.033 | 0.39 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.369 | 0.068 | air | asphere |
| 4 | 100 | 0.18 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.761 | 0.102 | air | asphere |
| 6 | infinity | 0.099 | air |  |
| 7 | 41.424 | 0.212 | 1.669 / 19.5 | element 3, asphere |
| 8 | 11.93 | 0.129 | air | asphere |
| 9 | infinity | 0.273 | air |  |
| 10 | -17.06 | 0.33 | 1.566 / 37.4 | element 4, asphere |
| 11 | -2.293 | 0.286 | air | asphere |
| 12 | 2.32 | 0.436 | 1.544 / 56 | element 5, asphere |
| 13 | 1.006 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.7614E-02 | 4.4401E-01 | -2.6969E+00 | 7.3597E+00 | -1.0776E+01 | 4.5511E+00 | 0 |
| 3 | 0 | -2.9034E-01 | 3.4979E-01 | -1.051E+00 | 5.2993E+00 | -1.0793E+01 | 5.4081E+00 | 0 |
| 4 | 0 | -3.2187E-01 | 1.945E+00 | -4.9909E+00 | 1.4794E+01 | -2.3354E+01 | 1.3503E+01 | 0 |
| 5 | 0 | -6.1645E-02 | 4.1319E-02 | 1.1957E+01 | -6.294E+01 | 1.5533E+02 | -1.4862E+02 | 0 |
| 7 | 0 | -4.8179E-01 | -2.876E+00 | 3.917E+01 | -3.0149E+02 | 1.4542E+03 | -4.259E+03 | 6.9045E+03 |
| 8 | 0 | -3.5773E-01 | -9.7849E-01 | 8.1152E+00 | -3.3335E+01 | 8.5109E+01 | -1.2942E+02 | 1.1147E+02 |
| 10 | 0 | 2.4148E-01 | -1.0819E+00 | 2.9794E+00 | -6.0105E+00 | 8.3455E+00 | -7.753E+00 | 4.4435E+00 |
| 11 | -1 | 1.428E-01 | -4.841E-01 | 1.1076E+00 | -1.1134E+00 | 4.3573E-01 | 6.2756E-02 | -1.1597E-01 |
| 12 | 0 | -6.4541E-01 | 1.055E-01 | 5.1678E-01 | -5.4523E-01 | 2.7153E-01 | -7.8738E-02 | 1.3601E-02 |
| 13 | -1 | -7.1599E-01 | 6.7686E-01 | -5.1406E-01 | 2.8755E-01 | -1.1263E-01 | 2.945E-02 | -4.8541E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -4.7587E+03 | 0 |
| 8 | -4.5848E+01 | 5.0001E+00 |
| 10 | -1.3832E+00 | 1.7675E-01 |
| 11 | 3.7838E-02 | -4.169E-03 |
| 12 | -1.301E-03 | 5.3103E-05 |
| 13 | 4.5486E-04 | -1.8462E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.14 | mm | 0.0731 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.11 | mm | 0.201 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
