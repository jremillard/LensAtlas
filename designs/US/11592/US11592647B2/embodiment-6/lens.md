# Miniature camera lens, 5 elements, 3.5 mm, f/1.41

- lens: US11592647B2/embodiment-6
- source: US11592647B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.5
- f_number: 1.41
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.5 mm at f/1.41, with a half field
of 40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5864 | 0.445 | 1.62 / 23.5 | element 1, asphere |
| 2 | 3.734 | 0.14 | air | asphere |
| 3 | infinity | 0.2806 | air | stop in the patent, stop |
| 4 | -256.867 | 0.5 | 1.64 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 17.3264 | 0.1531 | air | 4 in the patent, asphere |
| 6 | 1.5014 | 0.4607 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.2654 | 0.7552 | air | 6 in the patent, asphere |
| 8 | -2.5292 | 0.88 | 1.64 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -1.4381 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.6232 | 0.5593 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 1.0225 | 0.7814 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.4602 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.5936 | 4.6318E-02 | -3.737E-02 | 2.9842E-02 | -2.747E-02 | 1.0276E-02 | 3.386E-03 | -4.85E-03 |
| 2 | -12.3954 | 8.391E-03 | -5.667E-02 | 1.7534E-01 | -3.929E-01 | 5.2027E-01 | -4.2649E-01 | 2.1243E-01 |
| 4 | 99 | -7.389E-02 | 1.1298E-01 | -3.2446E-01 | 5.9592E-01 | -7.3047E-01 | 5.7593E-01 | -2.8021E-01 |
| 5 | -32.332 | -2.8922E-01 | 3.658E-01 | -4.9986E-01 | 5.6616E-01 | -4.8321E-01 | 2.867E-01 | -1.0994E-01 |
| 6 | -0.1869 | -2.2754E-01 | 1.8886E-01 | -2.727E-01 | 2.681E-01 | -1.8056E-01 | 7.9351E-02 | -2.199E-02 |
| 7 | -2.0071 | 7.4486E-02 | -1.2554E-01 | 8.2923E-02 | -3.321E-02 | 9.167E-03 | -2.97E-03 | 1.194E-03 |
| 8 | -1.78 | 8.1003E-02 | -1.0698E-01 | 1.2479E-01 | -1.0715E-01 | 6.9128E-02 | -2.889E-02 | 7.015E-03 |
| 9 | -0.9694 | 7.0821E-02 | -6.942E-02 | 6.764E-02 | -5.589E-02 | 3.5073E-02 | -1.499E-02 | 4.154E-03 |
| 10 | -2.1865 | -1.0256E-01 | 4.8829E-02 | -2.374E-02 | 1.0128E-02 | -3.22E-03 | 7E-04 | -9.7E-05 |
| 11 | -3.2349 | -5.484E-02 | 2.9668E-02 | -1.581E-02 | 6.402E-03 | -1.79E-03 | 3.29E-04 | -3.8E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.673E-03 | -1.9E-04 |
| 2 | -5.893E-02 | 7.008E-03 |
| 4 | 7.6584E-02 | -9E-03 |
| 5 | 2.4338E-02 | -2.36E-03 |
| 6 | 3.574E-03 | -2.7E-04 |
| 7 | -3E-04 | 3.05E-05 |
| 8 | -8.7E-04 | 3.98E-05 |
| 9 | -6.6E-04 | 4.49E-05 |
| 10 | 7.6E-06 | -2.6E-07 |
| 11 | 2.45E-06 | -6.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.88 | mm | 0.095 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.54 | mm | 0.204 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.95 | mm | 0.0556 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.9 deg | 2.95 | mm | 0.059 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, object distance.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
