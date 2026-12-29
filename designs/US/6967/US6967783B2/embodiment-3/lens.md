# Zoom lens, 5 elements, 100 mm, f/3.14

- lens: US6967783B2/embodiment-3
- source: US6967783B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.14
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 100 mm at f/3.14, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2238.588 | 29.66 | 1.50842 / 56.3 | element 1, asphere |
| 2 | 81.523 | 85.84 | air | asphere |
| 3 | 161.43 | 29.66 | 1.74077 / 27.8 | element 2 |
| 4 | 211.873 | 387.54 | air |  |
| 5 | infinity | 42.57 | air | stop |
| 6 | 113.777 | 45.37 | 1.50842 / 56.3 | element 3, asphere |
| 7 | -527.853 | 28.61 | air | asphere |
| 8 | infinity | 18.67 | 1.834 / 37.1 | element 4 |
| 9 | 89.055 | 62.81 | 1.48749 / 70.4 | element 5 |
| 10 | -183.9 | 232.677222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3265017 | 1.108616E-08 | -4.311875E-13 | 4.325617E-18 | 1.016506E-23 |
| 2 | -1.3330598 | 1.781621E-07 | 6.861265E-13 | 3.116119E-19 | 8.56317E-26 |
| 6 | 0.1215964 | -3.632382E-08 | -3.762618E-13 | -5.284419E-17 | 1.366602E-21 |
| 7 | -3.8841543 | 7.528045E-08 | 2.05134E-12 | 5.079908E-17 | 2.216854E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 232.677). The
  patent means something else, or the number was misread.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
