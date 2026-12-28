# Infrared lens, 6 elements, 3.01 mm, f/1.75

- lens: US12800881B2/embodiment-4
- source: US12800881B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 1.75
- half_field_deg: 65
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.01 mm at f/1.75, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.8768 | 1 | 1.54 / 44.8 | element 1, asphere |
| 2 | 11.0828 | 1.766 | air | asphere |
| 3 | infinity | 0.103 | air | stop |
| 4 | 88.088 | 1.093 | 1.526 / 55.9 | element 2, asphere |
| 5 | -4.0583 | 0.05 | air | asphere |
| 6 | -7.0844 | 0.429 | 1.664 / 16.3 | element 3, asphere |
| 7 | 14.0599 | 0.05 | air | asphere |
| 8 | 6.5596 | 2.494 | 1.564 / 30.2 | element 4, asphere |
| 9 | 6.6217 | 0.072 | air | asphere |
| 10 | 3.8385 | 2.6 | 1.553 / 37.4 | element 5, asphere |
| 11 | -2.7604 | -1.413 | air | asphere |
| 12 | infinity | 1.463 | air |  |
| 13 | 2.7575 | 1.141 | 1.664 / 16.3 | element 6, asphere |
| 14 | 1.7393 | 2.275 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.592482 | 3.53502E-02 | -6.56122E-03 | 1.08848E-03 | -1.27685E-04 | 9.77007E-06 | -4.30384E-07 | 8.3108E-09 |
| 2 | 10.7509 | 4.35497E-02 | -4.76282E-03 | 1.79197E-03 | -7.61193E-04 | 2.50536E-04 | -2.97349E-05 | 0 |
| 4 | 90 | 2.08995E-03 | -1.08282E-03 | -4.63613E-04 | -6.01349E-04 | 0 | 0 | 0 |
| 5 | 0.58648 | -3.88879E-02 | 1.65953E-02 | -1.06056E-02 | 2.65834E-03 | -2.76603E-04 | 0 | 0 |
| 6 | -4.37634 | -4.25846E-02 | 9.55191E-03 | -5.32874E-03 | 1.22784E-03 | -8.93072E-06 | 0 | 0 |
| 7 | 35.1199 | -1.66377E-02 | 7.41321E-04 | 8.09677E-04 | -1.80909E-04 | 1.04432E-05 | 0 | 0 |
| 8 | 1.69502 | -1.56252E-02 | 3.49159E-03 | -5.03705E-04 | 3.60103E-05 | -9.57523E-07 | 0 | 0 |
| 9 | 2.56599 | -9.19897E-02 | 2.59368E-02 | -4.9878E-03 | 6.38076E-04 | -5.36494E-05 | 2.66653E-06 | -5.83561E-08 |
| 10 | -0.827979 | -7.67066E-02 | 2.18707E-02 | -3.88834E-03 | 4.50512E-04 | -3.33773E-05 | 1.4218E-06 | -2.60772E-08 |
| 11 | -0.522618 | 2.15197E-02 | -3.91603E-03 | 6.81484E-04 | -7.53888E-05 | 5.43516E-06 | -2.37664E-07 | 4.87224E-09 |
| 13 | -1.05409 | -9.90748E-03 | 1.55498E-03 | -2.80955E-04 | 3.11759E-05 | -2.39709E-06 | 1.0784E-07 | -2.04739E-09 |
| 14 | -3.43848 | 3.20353E-03 | 3.72046E-04 | -2.3553E-04 | 3.68878E-05 | -3.21782E-06 | 1.50774E-07 | -2.95582E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.03 | mm | 0.0562 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 80.01 | mm | 0.64 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.83 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
