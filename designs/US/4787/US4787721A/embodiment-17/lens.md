# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-17
- source: US4787721A
- example: Embodiment 17 in text.md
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
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.536 | 9.71 | 1.7725 / 49.77 | element 1 |
| 2 | 103.323 | 6.5 | air |  |
| 3 | -96.792 | 4.5 | 1.75 / 25.14 | element 2 |
| 4 | 300.324 | 10.34 | air |  |
| 5 | 91.674 | 11 | 1.713 / 53.93 | element 3 |
| 6 | -104.28 | 0.5 | air |  |
| 7 | 401.247 | 5 | 1.4914 / 57.82 | element 4, asphere |
| 8 | 690.441 | 30 | air |  |
| 9 | -29.424 | 5.6 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -68.969 | 29.4341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.2547E-06 | 1.8468E-10 | -3.1085E-13 | -1.4772E-16 | 4.4654E-20 |
| 9 | 0 | 8.6954E-07 | -6.7422E-09 | 2.7903E-11 | -4.4825E-14 | 3.2917E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 17 in text.md |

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
  within 0.04 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
