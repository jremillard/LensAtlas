# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-13
- source: US4787721A
- example: Embodiment 13 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.9, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.248 | 10.92 | 1.60311 / 60.74 | element 1 |
| 2 | 101.7 | 3.6 | air |  |
| 3 | -1997.761 | 5 | 1.4914 / 57.82 | element 2 |
| 4 | 4028.034 | 4.67 | air | asphere |
| 5 | -148.661 | 4.85 | 1.84666 / 23.83 | element 3 |
| 6 | 121.642 | 6.69 | air |  |
| 7 | 86.47 | 12.01 | 1.7885 / 45.68 | element 4 |
| 8 | -77.803 | 32.87 | air |  |
| 9 | -28.629 | 6.77 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -73.346 | 27.884 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 2.543E-06 | 9.373E-10 | -9.2378E-13 | 1.6121E-15 | 6.0762E-20 |
| 9 | 0 | 6.9359E-07 | -1.3212E-09 | 1.1398E-11 | -2.0679E-14 | 1.8494E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 7, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The patent also prints the distance of the aspheric surface from its sphere at several heights. It
  shows that the last term of surface 4 has lost its sign or got a wrong one: A12 is printed as
  -0.60762 x 10^-19. With +0.60762 x 10^-19 the printed distances follow within 0.0001 (0.004
  before).
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.049 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
