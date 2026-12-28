# Telephoto lens, 6 elements, 14.42 mm, f/3.46

- lens: US11391919B2/embodiment-5
- source: US11391919B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: 3.46
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.42 mm at f/3.46, with a half field of 9.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.909 | 1.321 | 1.534 / 55.9 | element 1, asphere |
| 2 | 25.026 | 0.041 | air | asphere |
| 3 | -191.558 | 0.28 | 1.584 / 28.2 | element 2, asphere |
| 4 | 11.041 | 0.42 | air | asphere |
| 5 | 21.805 | 0.312 | 1.584 / 28.2 | element 3, asphere |
| 6 | 3.465 | 0.286 | air | asphere |
| 7 | infinity | 0.046 | air | stop |
| 8 | 4.91 | 0.89 | 1.589 / 61.3 | element 4, asphere |
| 9 | -36.951 | 1.271 | air | asphere |
| 10 | -5.056 | 0.297 | 1.566 / 37.4 | element 5, asphere |
| 11 | 5.843 | 0.175 | air | asphere |
| 12 | infinity | -0.125 | air |  |
| 13 | 3.842 | 0.505 | 1.669 / 19.5 | element 6, asphere |
| 14 | 11.89 | 3 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 3.749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.38072 | 1.946E-03 | 4.0663E-05 | -2.5562E-05 | 1.8343E-05 | -1.3133E-05 | 3.3908E-06 | -3.278E-07 |
| 2 | -99 | 4.624E-03 | -9.1093E-03 | 9.9557E-03 | -5.2448E-03 | 1.4754E-03 | -2.1158E-04 | 1.2098E-05 |
| 3 | -99 | 3.6925E-02 | -3.5077E-02 | 2.471E-02 | -1.0383E-02 | 2.5217E-03 | -3.2549E-04 | 1.7498E-05 |
| 4 | 20.202 | 5.5392E-02 | -5.0267E-02 | 2.5577E-02 | -7.5692E-03 | 7.3865E-04 | 1.2053E-04 | -2.2856E-05 |
| 5 | -99 | -2.2273E-02 | -1.9584E-02 | 1.9916E-02 | -8.9625E-03 | 2.2741E-03 | -2.9388E-04 | 1.361E-05 |
| 6 | -6.5742 | -5.8319E-02 | 3.2647E-02 | -7.5723E-03 | -7.4981E-05 | 8.0236E-04 | -1.4972E-04 | 0 |
| 8 | -16.115 | -2.8719E-03 | 2.666E-02 | -1.6125E-02 | 4.4646E-03 | -4.545E-04 | 0 | 0 |
| 9 | 25.564 | 9.2773E-03 | 6.2832E-03 | -9.1545E-03 | 2.9268E-03 | -3.1854E-04 | 0 | 0 |
| 10 | -50.446 | 1.6616E-02 | -9.6572E-02 | 4.5254E-02 | -1.4297E-02 | 3.9009E-03 | -5.8378E-04 | 0 |
| 11 | 6.434 | 5.7891E-02 | -1.1906E-01 | 5.9033E-02 | -1.4289E-02 | 1.597E-03 | -3.8781E-05 | 0 |
| 13 | -16.381 | -6.8726E-03 | 8.7438E-03 | -3.6472E-04 | -1.2225E-05 | -2.8912E-04 | 8.1709E-05 | 0 |
| 14 | -99 | -3.1141E-02 | 2.0379E-02 | -2.5855E-03 | 3.462E-03 | -3.4659E-03 | 1.1784E-03 | -1.3479E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.42 | mm | 0.0577 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.86 | mm | 0.143 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.1 | mm | 0.0568 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.42 | mm | 0.0594 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.28 | mm | 0.0662 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
