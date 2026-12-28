# Wide-angle lens, 5 elements, 1 mm, f/6.01

- lens: US8098441B2/embodiment-17
- source: US8098441B2
- example: Numerical Embodiment 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.01
- half_field_deg: 76.81
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective lens for endoscopes".
It has 5 elements and one aspheric surface. The focal length is 1 mm at f/6.01, with a half field of
76.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm). The patent says that both are at the e line, but its Abbe numbers are the glass catalogs' values for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.5 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.80901 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5688 | 0.4896 | 1.88815 / 40.76 | element 1 |
| 2 | 0.7351 | 0.5413 | air |  |
| 3 | 5.1986 | 0.627 | 1.85504 / 23.78 | element 2 |
| 4 | infinity | 0.0314 | air | stop |
| 5 | infinity | 1.5836 | 1.81078 / 40.88 | element 3 |
| 6 | -1.4484 | 0.0612 | air | asphere |
| 7 | 4.8629 | 1.1262 | 1.73234 / 54.68 | element 4 |
| 8 | -1.4689 | 0.3672 | 1.93429 / 18.9 | element 5 |
| 9 | -6.3545 | 0.75 | air |  |
| 10 | infinity | 1.65 | 1.51825 / 64.14 |  |
| 11 | infinity | 0.011562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.3449E-02 | 1.6201E-02 | 2.4472E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.00001 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.8482 | mm | 0.00739 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.80901 deg | 1.15 | mm | 0.023 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, wavelength.
- **Doubtful value** `bf` (calculated 1.73801): the value 1.8482 is the air-equivalent focus for the
  object at the finite distance (matches the table); the program's 1.738 is for infinity.
