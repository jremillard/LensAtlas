# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-12
- source: US4787721A
- example: Embodiment 12 in text.md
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
| 1 | 42.77 | 11 | 1.60311 / 60.74 | element 1 |
| 2 | 96.63 | 3.9 | air |  |
| 3 | 250 | 4.5 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 250 | 3.84 | air |  |
| 5 | -162.346 | 4.5 | 1.84666 / 23.83 | element 3 |
| 6 | 96.341 | 6.08 | air |  |
| 7 | 87.598 | 13.2 | 1.7885 / 45.68 | element 4 |
| 8 | -68.705 | 33.25 | air |  |
| 9 | -28.924 | 5.06 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -73.932 | 30.01417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.8122E-06 | 7.1317E-10 | -6.3952E-12 | 1.1011E-14 | -6.8127E-18 |
| 9 | 0 | 6.9426E-07 | -1.7404E-09 | 1.365E-11 | -2.2094E-14 | 1.8473E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 12 in text.md |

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
  within 0.036 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
