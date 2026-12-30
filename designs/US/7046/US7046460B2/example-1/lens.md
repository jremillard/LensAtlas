# Camera lens, 3 elements, 3.83 mm, f/2.98

- lens: US7046460B2/example-1
- source: US7046460B2
- example: Example 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.98
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system". It has 3 elements and 4 aspheric surfaces. The focal length is 3.83 mm at f/2.98, with a
half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.365 | 0.63 | 1.50913 / 56.2 | element 1, asphere |
| 3 | 2.622 | 0.46 | air |  |
| 4 | 2.75 | 0.7 | 1.50913 / 56.2 | element 2 |
| 5 | -47.775 | 0.6 | air | asphere |
| 6 | -5.474 | 0.62 | 1.57268 / 33.51 | element 3, asphere |
| 7 | 2.645 | 0.4 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 9 | infinity | 0.2327868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.664 | 7.93801E-03 | 1.59402E-02 | -2.6971E-03 |
| 5 | 612.567 | -2.6978E-02 | -1.22057E-02 | 4.1945E-02 |
| 6 | -43.85 | -4.22561E-01 | -5.25463E-02 | -7.90009E-02 |
| 7 | 0 | -2.59494E-01 | 5.15201E-02 | -4.92327E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table prints the index of the second lens as 4.50913; 1.50913 as in the other examples is
  used. The focal length then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
