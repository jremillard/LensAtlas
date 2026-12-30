# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-20
- source: US4787721A
- example: Embodiment 20 in text.md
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
| 1 | 45.222 | 9.71 | 1.6968 / 56.47 | element 1 |
| 2 | 119.891 | 6.5 | air |  |
| 3 | -97.267 | 4.5 | 1.84666 / 23.83 | element 2 |
| 4 | -2012.679 | 11 | air |  |
| 5 | 104.358 | 11 | 1.6968 / 56.47 | element 3 |
| 6 | -97.151 | 0.5 | air |  |
| 7 | 450.635 | 5 | 1.4914 / 57.82 | element 4, asphere |
| 8 | 248.754 | 30 | air |  |
| 9 | -28.02 | 5.6 | 1.4914 / 57.82 | element 5 |
| 10 | -69.03 | 26.49528 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.5889E-06 | 4.0665E-10 | -7.8674E-13 | -1.4663E-16 | 4.3834E-20 |
| 10 | 0 | -4.2819E-07 | -1.5018E-09 | 5.7165E-13 | -5.8685E-16 | -2.0779E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 20 in text.md |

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
  within 0.049 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
