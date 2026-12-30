# Wide-angle lens, 5 elements, 1.461 mm, f/2.31

- lens: US11782246B2/embodiment-2
- source: US11782246B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.461
- f_number: 2.31
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 1.461 mm at f/2.31, with a half field of 51.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.554 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.781 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.781 | air | printed place of the stop |
| 2 | 8.534 | 0.227 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.158 | 0.57 | air | 2 in the patent, asphere |
| 4 | 2.291 | 0.612 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.569 | 0.338 | air | 4 in the patent, asphere |
| 6 | -8.082 | 0.347 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 13.256 | 0.095 | air | 6 in the patent, asphere |
| 8 | -1.593 | 0.558 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.623 | 0.02 | air | 8 in the patent, asphere |
| 10 | 0.726 | 0.319 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 0.43 | 0.499 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.088 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 85.52 | 7.184E-01 | -1.145E+00 | 2.0132E+00 | 2.9183E-01 | -1.4284E+01 | 4.5347E+01 | -7.1633E+01 |
| 3 | 8.981 | 8.9148E-01 | 5.5904E-02 | -1.7858E+01 | 1.9586E+02 | -1.2067E+03 | 4.7476E+03 | -1.157E+04 |
| 4 | -15.887 | 6.5739E-02 | -4.6859E+00 | 1.5212E+02 | -3.342E+03 | 4.3932E+04 | -3.549E+05 | 1.7162E+06 |
| 5 | 0.042281 | -5.6635E-01 | 8.807E-01 | -1.3329E+01 | 1.0628E+02 | -6.3777E+02 | 2.5223E+03 | -6.3045E+03 |
| 6 | 99 | -8.3497E-01 | 4.1365E-01 | -1.0134E+01 | 7.0608E+01 | -2.5793E+02 | 4.5638E+02 | -1.1297E+02 |
| 7 | -99 | 2.1849E-01 | -2.4456E+00 | 8.1502E+00 | -2.0964E+01 | 4.2915E+01 | -6.1133E+01 | 5.4917E+01 |
| 8 | -54.048 | 1.8823E-01 | 5.2874E-01 | -6.2655E+00 | 1.9803E+01 | -3.295E+01 | 3.2798E+01 | -1.99E+01 |
| 9 | -0.92963 | 4.0644E-01 | 2.2184E-01 | -3.8301E+00 | 1.312E+01 | -2.5514E+01 | 3.2071E+01 | -2.5324E+01 |
| 10 | -5.4234 | -6.9927E-02 | -2.7108E-01 | 2.4143E-01 | 1.2793E-01 | -3.9487E-01 | 3.3483E-01 | -1.4823E-01 |
| 11 | -3.2102 | -1.6032E-01 | 4.6005E-02 | 1.465E-02 | -7.005E-03 | -7.7099E-03 | 6.8079E-03 | -2.2184E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.9088E+01 | -2.0394E+01 |
| 3 | 1.5933E+04 | -9.5332E+03 |
| 4 | -4.5554E+06 | 5.087E+06 |
| 5 | 8.9549E+03 | -5.597E+03 |
| 6 | -8.0708E+02 | 8.5241E+02 |
| 7 | -2.7846E+01 | 6.0744E+00 |
| 8 | 6.8979E+00 | -1.0668E+00 |
| 9 | 1.125E+01 | -2.1254E+00 |
| 10 | 3.4898E-02 | -3.447E-03 |
| 11 | 3.39E-04 | -2.0218E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.461 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.356 | mm | 0.0428 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.806 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.377 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.556 | mm | 0.0124 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.755 | mm | 0.022 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -7.44524): printed −7.377 is about 0.9% off what
  radii, thickness and index 1.6700 give (−7.445).
- Corrected on 2026-12-30: the stop is 0.554 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.781 leads there.
