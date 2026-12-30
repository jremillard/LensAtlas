# Miniature camera lens, 5 elements, 5.341 mm, f/2.97

- lens: US8804254B2/embodiment-2
- source: US8804254B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.341
- f_number: 2.97
- half_field_deg: 42.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 5.341 mm at f/2.97, with a half field of 42.83
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: 0.3133 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.5772 | 3.0061 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -2.8349 | 0.4537 | air | asphere |
| 3 | 4.4212 | 0.5314 | 1.634 / 23.9 | element 2, asphere |
| 4 | 1.9843 | 0.33 | air | asphere |
| 5 | 5.1042 | 0.7568 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -11.664 | 1.6472 | air | asphere |
| 7 | -2.5235 | 0.71 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -1.4436 | 0.0342 | air | asphere |
| 9 | 3.335 | 0.8858 | 1.5346 / 56.16 | element 5, asphere |
| 10 | 1.3464 | 0.75 | air | asphere |
| 11 | infinity | 0.3 | 1.5167 / 64.19 |  |
| 12 | infinity | 0.9385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.279E-03 | 2.089E-04 | -3.171E-05 | 1.976E-06 | 0 | 0 |
| 2 | -6.949 | 8.613E-03 | -8.701E-03 | 3.851E-03 | -8.89E-04 | 8.473E-05 | 0 |
| 3 | -2.962 | 1.432E-02 | -1.304E-02 | 2.813E-03 | 5.353E-04 | 0 | 0 |
| 4 | -1.769 | -2.943E-02 | 1.189E-02 | -5.581E-03 | 1.591E-03 | -1.348E-04 | 0 |
| 5 | 0 | -9.245E-03 | 3.445E-04 | -1.385E-04 | -1.27E-04 | 2.014E-05 | 0 |
| 6 | 0 | -4.303E-03 | 3.438E-04 | -3.22E-04 | 1.584E-04 | 2.158E-07 | 0 |
| 7 | -0.0473 | 3.379E-02 | -2.298E-03 | -2.683E-06 | 4.665E-05 | -6.256E-06 | 0 |
| 8 | -3.186 | -1.877E-03 | 2.036E-03 | 9.968E-05 | 3.777E-05 | 1.468E-06 | 8.955E-10 |
| 9 | -4.319 | -1.972E-02 | 1.382E-03 | -3.083E-05 | 0 | 0 | 0 |
| 10 | -4.809 | -1.105E-02 | 1.382E-03 | -5.493E-05 | 1.824E-06 | -1.863E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3411 | mm | 0.0214 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.877 | mm | 0.047 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.133 | mm | 0.0491 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.719 | mm | 0.0538 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.11 | mm | 0.0409 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.981 | mm | 0.0398 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful:** away from the axis the picture is not sharp (light spot above 0.1 mm; the sister
  examples have 0.01 mm). At least two aspheric terms seem misprinted: A6 of surfaces 9 and 10 are
  the same number, and A10 of surface 8 has the opposite sign of all sister examples. No repair is
  certain.
- The table gives the object at 450 mm; the printed image distance is the focus for that object.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -6.20318). The patent means something else, or the number was misread.
