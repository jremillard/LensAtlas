# Wide-angle lens, 3 elements, 0.771 mm, f/2.5

- lens: US12566313B2/embodiment-4
- source: US12566313B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.771
- f_number: 2.5
- half_field_deg: 62.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 3
elements and 6 aspheric surfaces. The focal length is 0.771 mm at f/2.5, with a half field of 62.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.982 | air | stop in the patent, stop |
| 2 | 2.817 | 0.547 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 0.456 | 0.384 | air | 2 in the patent, asphere |
| 4 | 1.489 | 0.725 | 1.6773 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.39 | 0.331 | air | 4 in the patent, asphere |
| 6 | 3.107 | 1.085 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.632 | 0.777 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.401 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -79.521 | 3.1642E-01 | -1.0367E+00 | 1.6241E+00 | -1.3409E+00 | 4.5526E-01 | 2.6384E-03 | 9.5749E-04 |
| 3 | -2.8714 | 2.4771E-01 | 4.5355E-01 | -3.7025E-01 | -5.0165E-01 | 2.8896E-01 | -2.6637E-04 | 4.1923E-03 |
| 4 | -0.87358 | 9.7879E-02 | 1.1917E-02 | -1.7923E-02 | -9.9673E-03 | -8.5779E-03 | -5.6573E-03 | -6.684E-03 |
| 5 | 195.47 | 3.7189E-02 | -1.0342E-02 | -8.1333E-03 | -5.5362E-03 | 8.4194E-04 | 3.6169E-03 | 2.6916E-03 |
| 6 | 5.1312 | 1.2085E-02 | -6.0304E-03 | -4.7044E-03 | -4.5962E-03 | -9.7519E-04 | -3.1754E-03 | 1.1604E-02 |
| 7 | -1.92892 | 8.2077E-02 | 1.3138E-03 | 1.8646E-03 | 4.0452E-03 | 1.1975E-02 | 1.2122E-02 | -1.3855E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.913E-03 | -5.7143E-03 |
| 3 | -3.9052E-03 | -1.8414E-04 |
| 4 | -5.8814E-04 | -9.1873E-03 |
| 5 | 4.4047E-03 | -5.425E-03 |
| 6 | 1.9014E-02 | 3.5973E-02 |
| 7 | -1.0209E-02 | -1.3547E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.771 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.085 | mm | 0.00868 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.622 | mm | 0.021 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.071 | mm | 0.00857 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.2 deg | 1.498 | mm | 0.03 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
