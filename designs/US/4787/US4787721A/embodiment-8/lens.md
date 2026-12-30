# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-8
- source: US4787721A
- example: Embodiment 8 in text.md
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
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.598 | 11.5 | 1.7425 / 52.51 | element 1 |
| 2 | 135.131 | 5.2 | air |  |
| 3 | -108.794 | 4.99 | 1.75 / 25.14 | element 2 |
| 4 | 191.408 | 5.99 | air |  |
| 5 | 267.312 | 4.5 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 244.433 | 3.48 | air |  |
| 7 | 104.98 | 9.8 | 1.713 | element 4 |
| 8 | -86.967 | 33.81 | air |  |
| 9 | -29.74 | 4.5 | 1.4914 / 57.82 | element 5 |
| 10 | -71.413 | 29.23922 | air | to the image, asphere |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.1491E-06 | -4.6729E-10 | 6.3229E-13 | -5.3817E-16 | 8.1621E-20 |
| 10 | 0 | -8.1366E-08 | -6.1156E-10 | -2.2577E-13 | 2.3718E-16 | -1.5867E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 8, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The patent prints the distance of the aspheric surfaces from their spheres at several heights;
  they follow from the terms within 0.0002.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
