# Miniature camera lens, 7 elements, 6.765 mm, f/1.9

- lens: US11237367B2/embodiment-3
- source: US11237367B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.765
- f_number: 1.9
- half_field_deg: 40.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solution Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.765 mm at f/1.9, with a half field of
40.92 degrees.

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
- Half field: 40.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.694 | air | stop in the patent, stop |
| 2 | 2.594 | 0.881 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 16.831 | 0.109 | air | 2 in the patent, asphere |
| 4 | 30.601 | 0.24 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.416 | 0.594 | air | 4 in the patent, asphere |
| 6 | -20.188 | 0.373 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | -61.56 | 0.147 | air | 6 in the patent, asphere |
| 8 | 39.178 | 0.649 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -35.605 | 0.589 | air | 8 in the patent, asphere |
| 10 | 7.528 | 0.448 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 5.335 | 0.43 | air | 10 in the patent, asphere |
| 12 | 2.993 | 0.725 | 1.545 / 55.81 | 11 in the patent, element 6, asphere |
| 13 | 6.91 | 1.095 | air | 12 in the patent, asphere |
| 14 | -14.614 | 0.545 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 4.253 | 0.305 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5163 / 64.14 | 15 in the patent |
| 17 | infinity | 0.56 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.1446E-03 | 7.5057E-03 | -1.3972E-02 | 1.7145E-02 | -1.321E-02 | 6.36E-03 | -1.849E-03 |
| 3 | 0 | 7.9155E-03 | -1.3554E-02 | 1.9575E-02 | -1.7942E-02 | 1.0258E-02 | -3.5002E-03 | 6.3062E-04 |
| 4 | 0 | 2.1913E-02 | -2.6961E-02 | 4.1883E-02 | -4.3674E-02 | 2.9546E-02 | -1.2551E-02 | 3.187E-03 |
| 5 | 0 | 2.0862E-02 | -1.7253E-02 | 2.2299E-02 | -1.1042E-02 | -8.5167E-03 | 1.6045E-02 | -9.7585E-03 |
| 6 | 0 | -1.0748E-02 | 2.4264E-03 | -2.893E-02 | 5.8711E-02 | -6.3851E-02 | 4.1356E-02 | -1.5938E-02 |
| 7 | 0 | -1.0367E-02 | -3.2811E-03 | -4.3459E-03 | 9.3502E-03 | -8.0876E-03 | 4.356E-03 | -1.4946E-03 |
| 8 | 0 | -1.7417E-02 | 1.6941E-02 | -4.8895E-02 | 6.4357E-02 | -5.0879E-02 | 2.4956E-02 | -7.443E-03 |
| 9 | 0 | -2.0599E-02 | 6.1529E-03 | -6.7986E-03 | 3.0121E-03 | -4.8647E-04 | -1.7638E-04 | 1.0463E-04 |
| 10 | 0 | -4.4326E-02 | 2.356E-02 | -1.0831E-02 | 2.8904E-03 | -4.0668E-04 | 1.0688E-06 | 9.5626E-06 |
| 11 | 0 | -7.5579E-02 | 3.4416E-02 | -1.1988E-02 | 2.7291E-03 | -3.823E-04 | 3.1153E-05 | -1.2754E-06 |
| 12 | -1 | -3.5149E-02 | 1.8861E-03 | 4.4388E-04 | -2.4021E-04 | 2.7936E-05 | 2.408E-06 | -8.0627E-07 |
| 13 | 0 | 7.4826E-03 | -1.2017E-02 | 4.0289E-03 | -8.8686E-04 | 1.2698E-04 | -1.154E-05 | 6.4285E-07 |
| 14 | 0 | -4.6921E-02 | 6.5425E-03 | -4.7999E-04 | 4.6638E-05 | -5.4474E-06 | 4.1286E-07 | -1.7739E-08 |
| 15 | -0.29013 | -4.891E-02 | 9.0026E-03 | -1.4798E-03 | 1.804E-04 | -1.4645E-05 | 7.5065E-07 | -2.3241E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9601E-04 | -2.0013E-05 |
| 3 | -3.726E-05 | -2.2784E-06 |
| 4 | -4.269E-04 | 2.1626E-05 |
| 5 | 2.7714E-03 | -3.0833E-04 |
| 6 | 3.3946E-03 | -3.0827E-04 |
| 7 | 3.0623E-04 | -2.7697E-05 |
| 8 | 1.2342E-03 | -8.6644E-05 |
| 9 | -2.055E-05 | 1.5129E-06 |
| 10 | -1.4868E-06 | 7.8958E-08 |
| 11 | 1.2755E-08 | 4.4018E-10 |
| 12 | 6.6392E-08 | -1.8773E-09 |
| 13 | -2.0061E-08 | 2.6885E-10 |
| 14 | 4.0245E-10 | -3.7752E-12 |
| 15 | 3.9719E-10 | -2.8898E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.765 | mm | 0.0271 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.925 deg | 6.016 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
