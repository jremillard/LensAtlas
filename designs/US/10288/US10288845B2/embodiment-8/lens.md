# Camera lens, 5 elements, 12.02 mm, f/2.69

- lens: US10288845B2/embodiment-8
- source: US10288845B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 2.69
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.02 mm at f/2.69, with a half field of 12.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.118 | 2.447 | 1.545 / 56 | element 1, asphere |
| 2 | -17.338 | 0.02 | air | asphere |
| 3 | infinity | 0.096 | air | stop |
| 4 | -5.941 | 0.469 | 1.639 / 23.3 | element 2, asphere |
| 5 | 12.268 | 0.285 | air | asphere |
| 6 | 8.925 | 0.654 | 1.544 / 56 | element 3, asphere |
| 7 | 8.514 | 0.7 | air | asphere |
| 8 | 17.686 | 0.357 | 1.544 / 56 | element 4, asphere |
| 9 | 3.704 | 0.088 | air | asphere |
| 10 | 3.024 | 0.473 | 1.66 / 20.4 | element 5, asphere |
| 11 | 5.303 | 0.509 | air | asphere |
| 12 | infinity | 1.351 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22805 | -2.1759E-03 | 1.1582E-03 | -8.0724E-04 | 2.5241E-04 | -4.8519E-05 | 4.8038E-06 | -1.8695E-07 |
| 2 | -42.129 | -4.1099E-02 | 7.2897E-02 | -5.641E-02 | 2.4265E-02 | -6.0008E-03 | 8.0195E-04 | -4.4915E-05 |
| 4 | -55.991 | -2.9294E-02 | 9.0755E-02 | -7.3614E-02 | 3.2535E-02 | -8.1845E-03 | 1.1018E-03 | -6.179E-05 |
| 5 | 54.1 | 4.8671E-02 | -3.7416E-02 | 7.8475E-02 | -7.7424E-02 | 3.9572E-02 | -9.9573E-03 | 9.4771E-04 |
| 6 | 27.844 | 1.059E-02 | -3.9419E-02 | 6.6101E-02 | -5.6024E-02 | 2.6178E-02 | -6.0835E-03 | 5.1095E-04 |
| 7 | 21.514 | 1.4863E-02 | -4.1448E-02 | 2.4269E-02 | -1.6405E-02 | 9.2486E-03 | -2.9626E-03 | 3.6827E-04 |
| 8 | -58.887 | 7.3739E-02 | -5.2504E-02 | -1.1048E-01 | 1.2973E-01 | -7.2776E-02 | 2.1744E-02 | -2.6333E-03 |
| 9 | -99 | 1.4606E-01 | -6.6229E-02 | -1.3132E-01 | 1.631E-01 | -8.5846E-02 | 2.3013E-02 | -2.5294E-03 |
| 10 | -41.14 | -4.6721E-03 | 2.8891E-02 | -7.2926E-02 | 8.1012E-02 | -4.51E-02 | 1.2573E-02 | -1.4021E-03 |
| 11 | -24.76 | -7.3756E-02 | 6.0096E-02 | -6.1936E-02 | 5.6112E-02 | -2.8133E-02 | 7.0181E-03 | -6.9344E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.0481 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.07 | mm | 0.0406 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -774.43 | mm | 6.2 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.69 | mm | 0.0695 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.85 | mm | 0.0788 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
