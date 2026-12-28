# Miniature camera lens, 3 elements, 4.298 mm, f/4.15

- lens: US7196855B2/example-6
- source: US7196855B2
- example: Example 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.298
- f_number: 4.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
4.298 mm at f/4.15.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.433 | 1.12 | 1.58313 / 59.4 | element 1, stop, asphere |
| 2 | -14.773 | 0.74 | air | asphere |
| 3 | -1.224 | 0.8 | 1.607 / 27 | element 2, asphere |
| 4 | -2.926 | 0.1 | air | asphere |
| 5 | 1.473 | 1.18 | 1.525 / 56 | element 3, asphere |
| 6 | 2.263 | 0.47 | air | asphere |
| 7 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.508385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.47631 | -5.88427E-02 | -1.0149E-01 | 3.2943E-01 | -6.5699E-01 | 0 |
| 2 | -49.973 | -3.98723E-02 | -8.65969E-02 | 5.89891E-02 | -5.34386E-02 | 0 |
| 3 | -6.30911 | -1.5762E-01 | 3.95791E-02 | -9.27235E-02 | 1.10077E-02 | -7.06172E-03 |
| 4 | 1.87037 | 6.88364E-03 | 1.45143E-02 | -3.81261E-03 | 1.49218E-03 | 2.61317E-04 |
| 5 | -5.33572 | -1.05776E-02 | 3.5347E-04 | 2.38176E-04 | -2.25288E-06 | -7.62576E-06 |
| 6 | -4.81074 | -3.27214E-02 | 6.34048E-03 | -1.53677E-03 | 2.48125E-04 | -1.77393E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.298 | mm | 0.0172 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.504 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 2.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
