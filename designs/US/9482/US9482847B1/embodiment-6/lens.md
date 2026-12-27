# Miniature camera lens, 6 elements, 3.202 mm

- lens: US9482847B1/embodiment-6
- source: US9482847B1
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.202
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.202 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.019 | air | stop |
| 2 | 2.718797781 | 0.468 | 1.565 / 58 | element 1, asphere |
| 3 | 28.45024666 | 0.271 | air | asphere |
| 4 | -9.911435762 | 0.619 | 1.565 / 58 | element 2, asphere |
| 5 | -2.711744868 | 0.42 | air | asphere |
| 6 | -0.8375783 | 0.359 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.016932481 | 0.05 | air | asphere |
| 8 | 109.3059869 | 0.8 | 1.565 / 58 | element 4, asphere |
| 9 | -1.32093355 | 0.05 | air | asphere |
| 10 | -1.63984928 | 0.237 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.398026532 | 0.05 | air | asphere |
| 12 | 16.18641495 | 0.411 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.942617937 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.533574 | -4.148899E-02 | -4.33596E-02 | 1.531088E-02 | -7.330333E-02 | 0 | 0 |
| 3 | 13.59259 | -8.560123E-02 | -6.855367E-02 | -3.59797E-02 | -3.171853E-02 | 0 | 0 |
| 4 | 42.91813 | -1.110779E-01 | -5.900091E-02 | -3.38985E-02 | -9.64098E-02 | 0 | 0 |
| 5 | -7.260579 | -1.350026E-01 | -1.188942E-02 | -5.207262E-03 | -1.6407E-02 | 0 | 0 |
| 6 | -0.8684821 | 1.242346E-02 | 4.356517E-02 | 2.384762E-02 | -3.886855E-03 | 0 | 0 |
| 7 | -0.9755421 | 3.056477E-02 | -3.580102E-03 | 2.03429E-02 | 1.267833E-04 | 0 | 0 |
| 8 | 50 | -1.566155E-02 | -2.777111E-03 | -5.211884E-04 | 2.82789E-04 | 0 | 0 |
| 9 | -7.362394 | -1.424094E-02 | 5.121533E-03 | 1.426417E-03 | -6.988744E-04 | 0 | 0 |
| 10 | -30.44498 | -8.378713E-03 | -1.180107E-03 | -9.27806E-04 | 1.847226E-04 | 4.432661E-05 | -3.177369E-05 |
| 11 | -29.8475 | -4.374818E-03 | -1.375009E-03 | 1.237652E-04 | -3.498573E-05 | -1.56286E-05 | 2.048379E-06 |
| 12 | 17.07193 | -4.699986E-02 | 7.6655E-03 | -5.550166E-04 | 2.669812E-05 | 4.009994E-06 | -2.554922E-06 |
| 13 | -6.884544 | -2.020136E-02 | 1.746632E-03 | -4.435729E-05 | -4.755952E-06 | -1.840945E-07 | 5.89374E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.202 | mm | 0.0128 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.269 | mm | 0.0422 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.388 | mm | 0.0511 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -35.041 | mm | 0.28 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.309 | mm | 0.0185 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.424 | mm | 0.0834 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.655 | mm | 0.0132 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated -34.5479), `f_element5` (calculated 10.5225). The patent means something
  else, or the number was misread.
