# Projection television lens with liquid cooling, 136.05 mm F/1.2, example 2

- lens: US5048940A/example-2
- source: US5048940A
- example: Example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.05
- f_number: 1.2
- half_field_deg: 21.92
- magnification: -0.12531
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Konica. The last lens
touches the liquid that cools the tube, so there is no air between them. Plastic lenses with
aspheres correct the large field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1258.938 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.92 degrees.
- Image: surface 16, sphere with the radius -4118.753.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.583 | 13 | 1.72391/43.7 |  |
| 2 | 10295.77 | 1 | air |  |
| 3 | 82.482 | 15.3 | 1.69661/53.2 |  |
| 4 | 196.607 | 7 | air |  |
| 5 | 1438.919 | 4.4 | 1.73429/28.5 |  |
| 6 | 74.611 | 53 | air |  |
| 7 | 96.269 | 27 | 1.60549/60.7 |  |
| 8 | -178.347 | 8.3 | air |  |
| 9 | -161.709 | 3.5 | 1.58975/30 |  |
| 10 | -424.825 | 34.95 | air |  |
| 11 | 421.195 | 5 | 1.49410/55 | asphere |
| 12 | -342.616 | 33.12 | air | asphere |
| 13 | -74.799 | 3.5 | 1.58975/30 | asphere |
| 14 | infinity | 16 | 1.41000 | cooling liquid |
| 15 | infinity | 7 | 1.54212 | face plate of the tube |
| 16 | -4118.753 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.16705E-07 | -7.36454E-11 | -1.21618E-14 | -9.43824E-18 |
| 12 | 0 | 3.70354E-09 | 1.22335E-11 | 1.46884E-15 | 2.3427E-18 |
| 13 | -0.542527 | 5.33484E-09 | 1.11594E-11 | 6.57146E-14 | -1.46494E-17 |
| 16 | 0 | -1.01227E-07 | -3.22772E-11 | 1.24553E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.05 | mm | 0.544 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 7.98; the
  picture then lies 7.47 behind the last surface, the patent prints 7 (this lens is so fast and the
  liquid so thick that the best focus is not the paraxial one).
- The picture tube has a curved phosphor: the last printed surface (16) is the image surface with
  the radius -4118.75.
- Wavelength: the index column is headed n_e.
- The table was read by an AI from the text of the patent and traced before it was taken.
