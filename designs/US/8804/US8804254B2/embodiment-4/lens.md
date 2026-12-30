# Miniature camera lens, 5 elements, 6.812 mm, f/3

- lens: US8804254B2/embodiment-4
- source: US8804254B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.812
- f_number: 3
- half_field_deg: 36.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 6.812 mm at f/3, with a half field of 36.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: 0.6896 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99 | 1.056 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -6.6 | 0.8462 | air | asphere |
| 3 | 5.71 | 0.8991 | 1.634 / 23.9 | element 2, asphere |
| 4 | 2.7193 | 0.2696 | air | asphere |
| 5 | 5.8214 | 0.8862 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -7.3376 | 1.9111 | air | asphere |
| 7 | -2.8103 | 0.6306 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -1.7782 | 0.179 | air | asphere |
| 9 | 7.062 | 1.6852 | 1.5346 / 56.16 | element 5, asphere |
| 10 | 2.0338 | 0.7 | air | asphere |
| 11 | infinity | 0.3 | 1.5167 / 64.19 |  |
| 12 | infinity | 1.2188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.525E-04 | 3.361E-04 | -3.163E-05 | 6.801E-06 | 0 | 0 |
| 2 | -1.362 | 9.231E-03 | -5.031E-03 | 3.173E-03 | -9.14E-04 | 1.019E-04 | 0 |
| 3 | -25.0742 | 7.532E-03 | -4.112E-03 | 1.242E-03 | -3.085E-04 | 0 | 0 |
| 4 | -1.2197 | -2.555E-02 | 1.168E-02 | -4.839E-03 | 1.154E-03 | -1.348E-04 | 0 |
| 5 | 0 | -7.349E-03 | 2.208E-03 | -5.325E-05 | 6.891E-05 | -2.073E-05 | 0 |
| 6 | 0 | -8.877E-04 | -5.675E-04 | -4.947E-04 | 2.066E-04 | -8.508E-06 | 0 |
| 7 | 0.1031 | 2.76E-02 | -1.404E-03 | -1.48E-04 | 3.618E-05 | -4.414E-06 | 0 |
| 8 | -2.3623 | 1.73E-03 | 1.125E-03 | 1.111E-05 | -4.242E-05 | 1.621E-06 | 1.555E-07 |
| 9 | 0.8808 | -1.622E-02 | 1.204E-03 | -3.666E-05 | 0 | 0 | 0 |
| 10 | -5.5167 | -7.31E-03 | 5.922E-04 | -4.202E-05 | 1.567E-06 | -2.419E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.8118 | mm | 0.0272 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 13.119 | mm | 0.105 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.168 | mm | 0.0733 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.192 | mm | 0.0495 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.432 | mm | 0.0595 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -6.026 | mm | 0.0482 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 7 is -1.404E-03, the patent text has 1.404E-03. All sister
  examples have a minus there, and only with it the picture is sharp over the field (light spot 6
  instead of 250 micrometres at half field).
- The table gives the object at 450 mm; the printed image distance is the focus for that object.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -9.27036). The patent means something else, or the number was misread.
- The patent prints A6 of surface 7 as 1.404e-003. With -0.001404 the image of a point is 2.4 um
  wide per mm of focal length in place of 96, so the printed number is a misprint. The table has the
  corrected number.
