# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-3
- source: US4787721A
- example: Embodiment 3 in text.md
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
| 1 | 39.635 | 13.58 | 1.7425 / 52.51 | element 1 |
| 2 | 140.441 | 3.93 | air |  |
| 3 | -179.613 | 4.53 | 1.75 / 25.14 | element 2 |
| 4 | 80.764 | 6.45 | air |  |
| 5 | 201.831 | 4.43 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 316.285 | 3.05 | air |  |
| 7 | 103.482 | 8.07 | 1.717 / 47.86 | element 4 |
| 8 | -105.78 | 16.64 | air |  |
| 9 | -32.981 | 4.03 | 1.4914 / 57.82 | element 5 |
| 10 | -44.97 | 6.54 | air |  |
| 11 | -25.868 | 4.53 | 1.4914 / 57.82 | element 6, asphere |
| 12 | -35.312 | 32.51751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -8.7983E-07 | 1.83E-10 | 1.0957E-12 | -6.6739E-16 | 7.8273E-20 |
| 11 | 0 | 7.3632E-07 | -5.901E-09 | 3.0835E-11 | -6.1675E-14 | 6.6071E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |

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
  within 0.03 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
