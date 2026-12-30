# Projection lens for measuring shapes with light patterns, 12 mm, f/2.4

- lens: US9658056B2/embodiment-1
- source: US9658056B2
- example: Embodiment 1 (Table 1) in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.0
- f_number: 2.4
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

This lens projects a striped pattern onto an object 2 m away, so that a camera can measure its
shape. By Canon Kabushiki Kaisha, from the patent "Projection apparatus for measurement system based
on exit pupil positions". The pupil stays at the same place for all field angles, so the simple
pinhole model used for measuring fits well.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2038.69 | 1.2 | 1.62 / 60.3 | element 1 |
| 2 | 20.45 | 12.49 | air |  |
| 3 | 69.67 | 3.77 | 1.755 / 27.6 | element 2 |
| 4 | -45.06 | 0.5 | air |  |
| 5 | 31.87 | 2.49 | 1.755 / 27.6 | element 3 |
| 6 | 72.98 | 1.88 | air |  |
| 7 | 23.65 | 1.2 | 1.487 / 70.4 | element 4 |
| 8 | 7.94 | 6.95 | air |  |
| 9 | -18.15 | 5 | 1.742 / 45 | element 5 |
| 10 | -9.48 | 0.01 | 1.742 / 45 | element 6 |
| 11 | -9.48 | 1.2 | 1.755 / 27.6 | element 7 |
| 12 | -58.97 | 1.5 | air |  |
| 13 | 228.53 | 2.31 | 1.487 / 70.4 | element 8 |
| 14 | -15.19 | -0.5 | air |  |
| 15 | infinity | 14.72 | air | stop |
| 16 | infinity | 1.2 | 1.755 / 27.6 | element 9 |
| 17 | 41.86 | 1.62 | air |  |
| 18 | -191.32 | 3.3 | 1.744 / 44.9 | element 10 |
| 19 | -23.82 | 0.5 | air |  |
| 20 | 32.72 | 3.65 | 1.744 / 44.9 | element 11 |
| 21 | -88.66 | 2.13 | air |  |
| 22 | infinity | 23.64 | 1.517 / 64.2 | prism |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 1.05 | 1.507 / 63.4 | cover glass |
| 25 | infinity | 1.11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed rounded | 12 | mm | 0.2 | printed | Embodiment 1 (Table 1) in text.md |
| pupil | exit pupil | distance behind surface 1, image of the stop through the lenses in front of it | 19.58 | mm | 0.2 | printed | Embodiment 1 (Table 1) in text.md |
| fA | focal length of the first lens | surfaces 1 and 2 | -32.11 | mm | 0.8 | printed | Embodiment 1 (Table 1) in text.md |
| fB | focal length of the second lens | surfaces 3 and 4 | 35.48 | mm | 1.4 | printed | Embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths printed for single lenses do not belong to the d line of the table but to blue
  light: with the dispersion given by the Abbe numbers they follow at 0.46 um (-32.114 and 35.481).
  With the printed indices they are -32.65 and 36.76. The wavelength is not printed.
- The last thickness is the printed one (1.11). The paraxial image at the d line lies at 1.34, in
  blue light at 1.14.
- Real light goes from the light modulator at the end of the table to the object. The table is given
  in the opposite direction.
- The table was read by an AI from the text of the patent and traced before it was taken.
