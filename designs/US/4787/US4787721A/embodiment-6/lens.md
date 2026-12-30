# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-6
- source: US4787721A
- example: Embodiment 6 in text.md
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
| 1 | 48.623 | 12.27 | 1.713 / 53.93 | element 1 |
| 2 | 170.332 | 4.23 | air |  |
| 3 | -130.473 | 4.53 | 1.75 / 25.14 | element 2 |
| 4 | 170.773 | 6.65 | air |  |
| 5 | -1652.891 | 4.53 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 302.195 | 5.03 | air |  |
| 7 | 88.476 | 10.06 | 1.6968 / 56.47 | element 4 |
| 8 | -88.476 | 34.01 | air |  |
| 9 | -29.707 | 4.53 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -70.535 | 29.1429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.356E-06 | -1.1639E-10 | -1.8166E-13 | -1.1967E-16 | 7.3177E-20 |
| 9 | 0 | 9.9171E-07 | -6.7905E-09 | 2.7689E-11 | -4.2806E-14 | 2.8858E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 6 in text.md |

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
  within 0.044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
