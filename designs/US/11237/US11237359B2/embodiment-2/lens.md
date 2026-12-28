# Miniature camera lens, 6 elements, 3.266 mm, f/2

- lens: US11237359B2/embodiment-2
- source: US11237359B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.266
- f_number: 2
- half_field_deg: 44.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.266 mm at f/2, with a half field of
44.77 degrees.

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
- Half field: 44.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.04 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.301 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.311 | 0.43 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 11.29 | 0.177 | air | 4 in the patent, asphere |
| 6 | 3.379 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 3.352 | 0.324 | air | 6 in the patent, asphere |
| 8 | -4.487 | 0.421 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.981 | 0.207 | air | 8 in the patent, asphere |
| 10 | -0.761 | 0.291 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.205 | 0.039 | air | 10 in the patent, asphere |
| 12 | 1.036 | 0.878 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.104 | 0.94 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.096313 | -7.5506E-02 | 4.828E-02 | -1.5429E-01 | 1.8807E-02 | 6.8834E-02 | 3.3065E-02 | -4.6976E-02 |
| 3 | 1.5236 | -9.5019E-03 | 2.7525E-02 | -2.9847E-01 | -1.2601E-01 | 2.9832E-01 | 3.0273E-01 | -4.1304E-01 |
| 4 | 1.4853 | 5.9801E-02 | 1.8419E-02 | -2.1023E-01 | -1.0359E-01 | 1.3449E-01 | 1.956E-01 | -3.3017E-01 |
| 5 | 0 | -1.0655E-01 | 7.2237E-02 | -1.849E-01 | 1.9876E-02 | 7.879E-02 | -1.0984E-01 | 2.7625E-02 |
| 6 | -5.975 | -1.1607E-01 | -5.2354E-02 | -9.9941E-02 | 2.0583E-02 | 1.0391E-01 | 9.0227E-02 | -6.6133E-02 |
| 7 | 3.4376 | -4.7204E-02 | -8.8659E-02 | -5.6072E-03 | 5.8092E-02 | 8.3212E-03 | -1.3599E-02 | 1.6849E-03 |
| 8 | 0 | -1.2552E-01 | 3.1722E-02 | 1.9685E-02 | -2.4252E-02 | -5.7635E-03 | 8.4208E-02 | -6.4987E-02 |
| 9 | 1.4355 | -1.2972E-01 | 4.8162E-02 | 2.4265E-02 | 8.0962E-03 | 9.8529E-03 | 5.1321E-03 | -1.2765E-04 |
| 10 | -5.826 | -2.677E-02 | -4.7505E-03 | 5.479E-03 | 2.2997E-04 | -3.8999E-03 | -1.7272E-03 | -6.2435E-05 |
| 11 | -5.2222 | 3.8969E-02 | -1.8145E-02 | -1.0548E-03 | 4.0674E-04 | 2.1226E-04 | 6.0758E-05 | -2.9685E-05 |
| 12 | -7.1662 | -7.3755E-02 | 1.1138E-02 | 1.1854E-04 | -4.7395E-05 | -5.3391E-06 | -2.0458E-06 | 3.34E-07 |
| 13 | -4.4917 | -3.8871E-02 | 6.7461E-03 | -9.4733E-04 | 5.3748E-05 | -4.6307E-07 | -7.2619E-08 | 7.057E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.266 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.775 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
