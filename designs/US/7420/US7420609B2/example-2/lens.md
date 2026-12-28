# Miniature camera lens, 3 elements, 3.56 mm, f/2.88

- lens: US7420609B2/example-2
- source: US7420609B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pick-up lens, image
pick-up unit, and mobile terminal provided with this image pick-up unit". It has 3 elements and 6
aspheric surfaces. The focal length is 3.56 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.711 | 0.9 | 1.5318 / 56 | element 1, asphere |
| 2 | 9.269 | 0.25 | air | asphere |
| 3 | infinity | 0.46 | air | stop in the patent, stop |
| 4 | -1.167 | 0.98 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.748 | 0.1 | air | 4 in the patent, asphere |
| 6 | 26.83 | 0.65 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 1.453 | 1.485046 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.39466 | -1.2079E-02 | -1.2057E-02 | 1.0097E-02 | -1.313E-02 | -1.3131E-03 |
| 2 | -50.161 | -2.1126E-02 | -2.2793E-03 | -8.4925E-02 | 8.1561E-02 | -2.0674E-02 |
| 4 | -0.11669 | -8.9955E-02 | -4.2579E-01 | 4.545E-01 | -3.4676E-02 | -1.9504E-12 |
| 5 | -2.9889 | -3.228E-01 | 2.5266E-01 | -1.9425E-01 | 7.7611E-02 | 6.3548E-03 |
| 6 | 100 | -8.857E-02 | 5.4138E-02 | -1.1331E-02 | -6.029E-04 | 2.8396E-04 |
| 7 | -16.1 | -8.8969E-02 | 2.4322E-02 | -3.9028E-03 | 3.0577E-04 | -4.0629E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.48 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.305 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, conic constants.
