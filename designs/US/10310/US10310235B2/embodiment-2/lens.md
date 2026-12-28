# Miniature camera lens, 5 elements, 5.903 mm, f/2.6

- lens: US10310235B2/embodiment-2
- source: US10310235B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.903
- f_number: 2.6
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera lens". It has 5
elements and 10 aspheric surfaces. The focal length is 5.903 mm at f/2.6, with a half field of 23.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop in the patent, stop |
| 2 | 1.46993 | 0.737 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -98.45632 | 0.063 | air | 2 in the patent, asphere |
| 4 | -57.96307 | 0.223 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.87393 | 0.689 | air | 4 in the patent, asphere |
| 6 | 4.98697 | 0.259 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | 9.79851 | 0.665 | air | 6 in the patent, asphere |
| 8 | -900.89018 | 0.233 | 1.5352 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | 4.1913 | 1.027 | air | 8 in the patent, asphere |
| 10 | -5.22271 | 0.588 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -27.56097 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.326 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.011436 | -1.3163E-02 | 1.7579E-02 | -2.3871E-02 | 2.1109E-02 | -3.4973E-03 | -2.0513E-03 | -1.2363E-03 |
| 3 | 0 | 2.4519E-02 | 3.433E-03 | 3.3228E-02 | -1.3965E-02 | -1.1899E-02 | -2.054E-02 | 1.5998E-02 |
| 4 | 0 | 4.4119E-02 | 1.127E-02 | 1.3162E-02 | -1.058E-02 | -1.0368E-02 | -9.3558E-03 | 1.2552E-02 |
| 5 | 5.8105 | -8.3275E-04 | 6.0402E-02 | -3.5153E-02 | -7.2855E-02 | 5.5462E-02 | 1.205E-01 | -8.7796E-02 |
| 6 | -12.778 | -1.9899E-02 | -1.883E-03 | 2.2533E-03 | 2.2205E-02 | 1.7718E-02 | 1.2573E-02 | -1.864E-02 |
| 7 | -134.34 | -3.407E-02 | 2.29E-02 | -5.0328E-02 | 5.5876E-02 | 4.727E-02 | -3.529E-02 | 4.9808E-03 |
| 8 | -79830000 | -2.912E-01 | 1.759E-02 | 9.4376E-03 | -1.2225E-02 | 4.3408E-02 | -1.8149E-02 | -7.3863E-03 |
| 9 | -31.306 | -1.7406E-01 | 4.2946E-02 | 2.0257E-02 | 1.8057E-03 | -7.3572E-03 | 1.8129E-03 | -1.7198E-04 |
| 10 | 4.0844 | -5.4373E-02 | 1.5824E-02 | -1.4311E-03 | -5.2212E-04 | 1.9064E-04 | 5.3495E-05 | -1.5082E-05 |
| 11 | -755.24 | -8.6772E-02 | 2.1463E-02 | -5.2992E-03 | 8.5587E-04 | -8.9638E-06 | -5.519E-05 | 9.4257E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.903 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.134 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.034 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.794 | mm | 0.0624 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.958 | mm | 0.0957 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.9 deg | 2.652 | mm | 0.053 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
