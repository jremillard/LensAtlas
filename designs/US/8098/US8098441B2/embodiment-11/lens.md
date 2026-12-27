# Camera lens, 5 elements, 1 mm, f/6.33

- lens: US8098441B2/embodiment-11
- source: US8098441B2
- example: Numerical Embodiment 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.33
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Medical Systems Corp. from the patent "Objective lens for endoscopes". It
has 5 elements and one aspheric surface. The focal length is 1 mm at f/6.33.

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
| 1 | 7.8792 | 0.4581 | 1.88815 / 40.76 | element 1 |
| 2 | 0.6923 | 0.548 | air |  |
| 3 | 6.0626 | 0.8222 | 1.81078 / 40.88 | element 2 |
| 4 | infinity | 0.0355 | air | stop |
| 5 | infinity | 1.5495 | 1.81078 / 40.88 | element 3 |
| 6 | -1.5499 | 0.1175 | air | asphere |
| 7 | 4.2882 | 1.2098 | 1.73234 / 54.68 | element 4 |
| 8 | -1.4682 | 0.3641 | 1.93429 / 18.9 | element 5 |
| 9 | -7.1899 | 1.36 | air |  |
| 10 | infinity | 1 | 1.51825 / 64.14 |  |
| 11 | infinity | 0.003294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 6.1204E-03 | 4.1123E-03 | 1.346E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.00005 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.0219 | mm | 0.00809 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.90515). The patent means something else, or the number was misread.
