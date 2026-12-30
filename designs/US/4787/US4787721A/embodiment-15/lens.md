# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-15
- source: US4787721A
- example: Embodiment 15 in text.md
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
| 1 | 40.002 | 11.55 | 1.713 / 53.93 | element 1 |
| 2 | 73.989 | 7.35 | air |  |
| 3 | -112.095 | 4.47 | 1.84666 / 23.83 | element 2 |
| 4 | 297.669 | 8 | air |  |
| 5 | 56.236 | 11.01 | 1.6968 / 56.47 | element 3 |
| 6 | -99.544 | 0.5 | air |  |
| 7 | -880.033 | 5.03 | 1.4914 / 57.82 | element 4, asphere |
| 8 | 170.388 | 25.55 | air |  |
| 9 | -24.063 | 3.82 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -75.136 | 0.5 | air |  |
| 11 | -220.365 | 7.04 | 1.7725 / 49.77 | element 6 |
| 12 | -100.639 | 26.51965 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -3.3701E-06 | 2.1986E-10 | 1.5898E-12 | -1.9714E-15 | -6.4675E-20 |
| 9 | 0 | 3.2305E-06 | -9.5353E-09 | 3.9815E-11 | -5.156E-14 | 7.3964E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 6, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The first list of aspheric terms is headed "r_4", but the star in the table marks surface 7, and
  the lens is sharp only so.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
