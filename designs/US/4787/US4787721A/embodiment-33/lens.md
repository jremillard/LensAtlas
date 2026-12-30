# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-33
- source: US4787721A
- example: Embodiment 33 in text.md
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
6 elements and 1 aspheric surface. The focal length is 100 mm at f/1.9, with a half field of 32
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
| 1 | 41.658 | 10.99 | 1.60311 / 60.74 | element 1 |
| 2 | 97.435 | 3.89 | air |  |
| 3 | 199.944 | 4.37 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 171.568 | 4.09 | air |  |
| 5 | -183.272 | 4.39 | 1.84666 / 23.83 | element 3 |
| 6 | 106.63 | 6.27 | air |  |
| 7 | 81.287 | 12.92 | 1.7885 / 45.68 | element 4 |
| 8 | -78.516 | 29.69 | air |  |
| 9 | -29.918 | 3.82 | 1.51763 / 53.47 | element 5 |
| 10 | -139.845 | 0.5 | air |  |
| 11 | -221.492 | 7.05 | 1.7725 / 49.77 | element 6 |
| 12 | -120.437 | 27.68519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.5836E-06 | 1.5915E-09 | -8.1942E-12 | 1.2817E-14 | -7.4104E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 33 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 6, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The patent also prints the distance of the aspheric surface from its sphere at several heights. It
  shows that the power of ten of A6 of surface 3 is wrong: 0.15915 x 10^-3 is printed, 10^-8 is
  right. The printed distances then follow within 0.0001.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
