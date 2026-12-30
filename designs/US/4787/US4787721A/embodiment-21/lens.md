# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-21
- source: US4787721A
- example: Embodiment 21 in text.md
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
| 1 | 65 | 6 | 1.4914 / 57.82 | element 1 |
| 2 | 60 | 1.5 | air | asphere |
| 3 | 46.417 | 10.78 | 1.7425 / 52.51 | element 2 |
| 4 | 172.778 | 4.02 | air |  |
| 5 | -181.789 | 4.99 | 1.75 / 25.14 | element 3 |
| 6 | 164.921 | 14.98 | air |  |
| 7 | 84.856 | 9.02 | 1.6968 / 56.47 | element 4 |
| 8 | -163.67 | 29.68 | air |  |
| 9 | -26.328 | 2.63 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -89.961 | 0.5 | air |  |
| 11 | -180.194 | 8.67 | 1.7725 / 49.77 | element 6 |
| 12 | -99.757 | 23.54135 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.6446E-07 | -4.7204E-10 | 1.1662E-12 | -9.2744E-16 | 4.0047E-19 |
| 9 | 0 | 1.4633E-07 | 3.5709E-09 | 1.1901E-11 | -5.275E-14 | 7.3951E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 21 in text.md |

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
  within 0.042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
