# Miniature camera lens, 6 elements, 4.032 mm, f/2.1

- lens: US10935763B2/embodiment-3
- source: US10935763B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.032
- f_number: 2.1
- half_field_deg: 43.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.032 mm at f/2.1, with a half field of
43.81 degrees.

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
- Half field: 43.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.115 | 0.445 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 10.48 | 0.035 | air | 2 in the patent, asphere |
| 4 | 4.336 | 0.316 | 1.9229 / 18.9 | 3 in the patent, element 2, asphere |
| 5 | 3.435 | 0.339 | air | 4 in the patent, asphere |
| 6 | -4.611 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -41.826 | 0.039 | air | 6 in the patent, asphere |
| 8 | 6.292 | 0.524 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -8.495 | 0.777 | air | 8 in the patent, asphere |
| 10 | -74.606 | 0.611 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -2.288 | 0.845 | air | 10 in the patent, asphere |
| 12 | -1.572 | 0.2 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.488 | 0.158 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36018 | 4.2909E-03 | 1.0552E-02 | -2.6527E-02 | 1.7872E-02 | -4.3411E-03 | -3.3914E-03 | -1.1255E-03 |
| 3 | -188.28 | -1.6692E-03 | -3.6699E-03 | 1.0503E-02 | -7.4447E-03 | -9.7351E-03 | 5.7773E-04 | -9.1222E-04 |
| 4 | -4.5291 | -1.7319E-02 | 1.0137E-02 | 1.0624E-02 | 2.0002E-03 | -1.9855E-03 | -4.2806E-03 | 1.6771E-03 |
| 5 | 5.1184 | -3.8841E-02 | -1.4928E-02 | 1.0579E-03 | -1.3241E-03 | -1.0821E-04 | 2.6934E-03 | -5.6027E-03 |
| 6 | 11.034 | -8.9231E-03 | -5.4317E-02 | -2.0243E-03 | 5.9624E-03 | -2.0639E-02 | -2.3506E-02 | 2.8537E-02 |
| 7 | 774.67 | -5.0726E-02 | 3.7091E-02 | 1.2275E-02 | -1.6895E-02 | 3.3354E-03 | -3.8106E-03 | 2.9443E-03 |
| 8 | -48.013 | -9.7499E-02 | 5.7043E-02 | -1.4826E-03 | -3.2649E-03 | -4.3529E-04 | -2.4672E-04 | 3.5355E-04 |
| 9 | -63.898 | -6.7267E-02 | -8.2723E-03 | -2.503E-03 | 2.9877E-03 | 3.7187E-04 | 4.6783E-04 | 1.9821E-04 |
| 10 | 1290.4 | -7.4074E-03 | 2.9248E-03 | -3.028E-03 | 4.0447E-04 | -2.423E-05 | -3.8451E-06 | 2.5956E-06 |
| 11 | -0.35915 | 2.5086E-02 | 4.9275E-03 | -1.8205E-03 | 2.4277E-04 | -3.3853E-06 | -1.7485E-07 | -1.046E-07 |
| 12 | -2.9711 | -3.7146E-02 | 7.7038E-03 | 1.1595E-04 | -6.5469E-05 | -7.8017E-06 | 1.586E-06 | -6.1988E-08 |
| 13 | 3.1865 | -3.2575E-02 | 3.9211E-03 | -3.215E-04 | 7.8329E-06 | -4.0012E-06 | 7.1181E-07 | -3.7893E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.032 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
