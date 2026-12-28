# Infrared lens, 4 elements, 3.3 mm, f/1.33

- lens: US10302916B2/embodiment-4
- source: US10302916B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 1.33
- half_field_deg: 35.6
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.3 mm at f/1.33, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 2.462 | 0.624 | 1.619 / 23.5 | element 1, asphere |
| 3 | 7.283 | 0.573 | air | asphere |
| 4 | 4.027 | 0.26 | 1.536 / 55.9 | element 2, asphere |
| 5 | 5.278 | 0.644 | air | asphere |
| 6 | -0.986 | 0.499 | 1.619 / 23.5 | element 3, asphere |
| 7 | -1.16 | 0.035 | air | asphere |
| 8 | 1.332 | 0.693 | 1.619 / 23.5 | element 4, asphere |
| 9 | 1.538 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -14.572 | 9.9567E-02 | -8.32E-02 | 3.0375E-02 | -1.837E-03 | -4.2558E-03 | 0 | 0 |
| 3 | 4.9986 | -4.2857E-02 | -3.9066E-03 | -1.6391E-02 | 7.002E-03 | -1.6961E-03 | 0 | 0 |
| 4 | 5.1165 | 6.4672E-02 | -3.8797E-01 | 4.1651E-01 | -3.5606E-01 | 1.6384E-01 | -2.7783E-02 | 0 |
| 5 | -85.195 | 2.0985E-01 | -4.175E-01 | 3.3986E-01 | -1.6065E-01 | 1.8274E-02 | 1.2137E-02 | -3.105E-03 |
| 6 | -0.8334 | 3.5827E-01 | -4.2228E-01 | 3.3834E-01 | -1.396E-01 | 2.7994E-02 | -7.8697E-04 | -4.508E-04 |
| 7 | -0.5568 | 9.0846E-02 | -1.4198E-01 | 2.7249E-01 | -3.0204E-01 | 1.8522E-01 | -5.3587E-02 | 5.8363E-03 |
| 8 | -4.0299 | -4.3345E-02 | 3.4246E-02 | -2.3955E-02 | 9.1354E-03 | -1.8252E-03 | 1.6679E-04 | -4.4947E-06 |
| 9 | -0.58804 | -1.748E-01 | 9.365E-02 | -5.1721E-02 | 1.8143E-02 | -3.8451E-03 | 4.445E-04 | -2.1968E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.56 | mm | 0.236 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 112.96 | mm | 0.904 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated 110.083): element 3 is a weak lens; its printed focal
  length is very sensitive to the rounding of radii, thickness and index (calculated 110.08, printed
  112.96).
