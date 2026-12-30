# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-9
- source: US4787721A
- example: Embodiment 9 in text.md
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
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.834 | 10.99 | 1.60311 / 60.74 | element 1 |
| 2 | 84.827 | 3.88 | air |  |
| 3 | 164.897 | 4.49 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 106.272 | 4.49 | air |  |
| 5 | -163.359 | 4.49 | 1.84666 / 23.83 | element 3 |
| 6 | 149.525 | 3.99 | air |  |
| 7 | 78.408 | 13.16 | 1.7725 / 49.77 | element 4 |
| 8 | -80.748 | 29.68 | air |  |
| 9 | -25.864 | 3.82 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -100.347 | 0.5 | air |  |
| 11 | -200.546 | 7.04 | 1.781 | element 6 |
| 12 | -100.581 | 27.55397 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.7446E-06 | 1.7177E-09 | -8.5908E-12 | 1.3103E-14 | -7.3939E-18 |
| 9 | 0 | 1.5781E-07 | 3.9918E-09 | 1.2694E-11 | -5.1672E-14 | 7.3965E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 6, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The patent prints the distance of the aspheric surfaces from their spheres at several heights;
  they follow from the terms within 0.0002.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.047 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
