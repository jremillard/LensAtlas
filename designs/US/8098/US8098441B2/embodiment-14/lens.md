# Camera lens, 5 elements, 1 mm, f/6.25

- lens: US8098441B2/embodiment-14
- source: US8098441B2
- example: Numerical Embodiment 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Medical Systems Corp. from the patent "Objective lens for endoscopes". It
has 5 elements and one aspheric surface. The focal length is 1 mm at f/6.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8003 | 0.4534 | 1.88815 / 40.76 | element 1 |
| 2 | 0.6509 | 0.42 | air |  |
| 3 | 5.272 | 0.6053 | 1.93429 / 18.9 | element 2 |
| 4 | infinity | 0.0322 | air | stop |
| 5 | infinity | 1.5013 | 1.81078 / 40.88 | element 3 |
| 6 | -1.3006 | 0.0567 | air | asphere |
| 7 | 4.8259 | 1.0427 | 1.73234 / 54.68 | element 4 |
| 8 | -1.3601 | 0.34 | 1.93429 / 18.9 | element 5 |
| 9 | -7.0908 | 1.2114 | air |  |
| 10 | infinity | 1.0011 | 1.51825 / 64.14 |  |
| 11 | infinity | 0.005022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.9581E-02 | 1.7765E-02 | 1.4906E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.00015 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.8759 | mm | 0.0075 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.75775). The patent means something else, or the number was misread.
