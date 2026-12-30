# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-1
- source: US4787721A
- example: Embodiment 1 in text.md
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
| 1 | 43.479 | 11.44 | 1.7725 / 49.77 | element 1 |
| 2 | 124.828 | 4.43 | air |  |
| 3 | -159.644 | 4.77 | 1.76182 / 26.55 | element 2 |
| 4 | 103.019 | 5.84 | air |  |
| 5 | 233.488 | 4.43 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 322.928 | 2.94 | air |  |
| 7 | 80.815 | 10.56 | 1.62135 / 61.28 | element 4 |
| 8 | -91.73 | 29.68 | air |  |
| 9 | -25.829 | 3.82 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -100.227 | 0.5 | air |  |
| 11 | -201.268 | 7.04 | 1.77551 / 37.9 | element 6 |
| 12 | -100.433 | 25.63314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.3589E-06 | 2.1943E-11 | -1.2365E-13 | -9.0639E-17 | 8.4105E-20 |
| 9 | 0 | 1.1637E-06 | 9.2487E-10 | 1.893E-11 | -5.163E-14 | 7.3966E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 8, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The last printed distance of surface 5 from its sphere, 0.4099 at a height of 23.2, does not fit
  the printed terms (0.4027); all others do.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
