# Miniature camera lens, 3 elements, 3.56 mm, f/2.82

- lens: US7196855B2/example-2
- source: US7196855B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
3.56 mm at f/2.82.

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
| 1 | infinity | 0.2 | air | stop in the patent, stop |
| 2 | 2.935 | 1.24 | 1.497 / 56 | 1 in the patent, element 1, asphere |
| 3 | -1.927 | 0.42 | air | 2 in the patent, asphere |
| 4 | -0.886 | 0.82 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | -2.596 | 0.2 | air | 4 in the patent, asphere |
| 6 | 1.217 | 1 | 1.497 / 56 | 5 in the patent, element 3, asphere |
| 7 | 2.107 | 1.607277 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.7943 | -1.4869E-02 | -1.0811E-02 | -2.8303E-02 | 1.0732E-02 | 0 |
| 3 | 1.2219 | 4.6746E-02 | 1.7599E-02 | -5.4338E-02 | 2.5193E-02 | 0 |
| 4 | -3.4812 | -2.3751E-02 | 7.9632E-02 | -5.7217E-02 | -8.2616E-03 | 1.4117E-02 |
| 5 | -1.3161 | 3.5093E-02 | 1.5006E-02 | -2.4508E-03 | -2.475E-03 | 1.027E-03 |
| 6 | -3.675 | 1.5979E-02 | -1.1979E-02 | 1.0441E-03 | -1.2424E-04 | -8.4E-06 |
| 7 | -1.0422 | -2.3963E-02 | 3.5702E-04 | -3.254E-03 | 8.9657E-04 | -7.7167E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.608 | mm | 0.00643 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.12 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
