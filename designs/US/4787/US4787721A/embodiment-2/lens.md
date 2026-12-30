# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-2
- source: US4787721A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 6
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
6 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.9, with a half field of 32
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
| 1 | 43.479 | 12.56 | 1.7425 / 52.51 | element 1 |
| 2 | 127.449 | 4.53 | air |  |
| 3 | -150.004 | 4.82 | 1.76182 / 26.55 | element 2 |
| 4 | 108.51 | 6.43 | air |  |
| 5 | 225.705 | 4.43 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 303.611 | 3 | air |  |
| 7 | 87.434 | 9.07 | 1.6405 / 60.08 | element 4 |
| 8 | -138.442 | 12.59 | air |  |
| 9 | 1006.339 | 6.04 | 1.67003 / 47.15 | element 5 |
| 10 | -98.621 | 10.07 | air |  |
| 11 | -29.026 | 4.53 | 1.4914 / 57.82 | element 6, asphere |
| 12 | -222.004 | 34.80801 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -8.0812E-07 | 4.1922E-11 | 4.9406E-13 | -4.8023E-16 | 7.7604E-20 |
| 11 | 0 | 1.7571E-06 | -1.6052E-09 | 1.5277E-11 | -2.2836E-14 | 2.2169E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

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
  within 0.033 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
