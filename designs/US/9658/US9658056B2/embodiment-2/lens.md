# Camera lens for measuring shapes, 25 mm, f/2.4

- lens: US9658056B2/embodiment-2
- source: US9658056B2
- example: Embodiment 2 (Table 2) in text.md
- type: machine vision lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.0
- f_number: 2.4
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: AI

## Description

This lens takes the picture of an object 1 m away, onto which stripes are projected, to measure its
shape. By Canon Kabushiki Kaisha, from the patent "Projection apparatus for measurement system based
on exit pupil positions". The pupil stays at the same place for all field angles, so the simple
pinhole model used for measuring fits well.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.9 | 5 | 1.487 / 70.4 | element 1 |
| 2 | 52.28 | 7.31 | air |  |
| 3 | 97.15 | 10 | 1.745 / 42.8 | element 2 |
| 4 | -57.8 | 16.01 | air |  |
| 5 | 15.84 | 5.08 | 1.653 / 54.6 | element 3 |
| 6 | 28.77 | 0.78 | air |  |
| 7 | 16.64 | 2.14 | 1.755 / 27.6 | element 4 |
| 8 | 8.11 | 5 | air |  |
| 9 | 14.65 | 4.27 | 1.755 / 27.6 | element 5 |
| 10 | 10.77 | 6.37 | air |  |
| 11 | -15.52 | 5.72 | 1.542 / 65.3 | element 6 |
| 12 | -10.68 | 1 | air |  |
| 13 | infinity | 21.86 | air | stop |
| 14 | 62.16 | 3.3 | 1.487 / 70.4 | element 7 |
| 15 | -39.64 | 1.99 | air |  |
| 16 | 29.17 | 4.1 | 1.487 / 70.4 | element 8 |
| 17 | 759.66 | 17.29 | air |  |
| 18 | infinity | 1.05 | 1.507 / 63.4 | cover glass |
| 19 | infinity | 1.11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed rounded | 25 | mm | 0.8 | printed | Embodiment 2 (Table 2) in text.md |
| pupil | entrance pupil | distance behind surface 1, image of the stop through the lenses in front of it | 53.12 | mm | 0.2 | printed | Embodiment 2 (Table 2) in text.md |
| fA | focal length of the first lens | surfaces 1 and 2 | -51.38 | mm | 0.8 | printed | Embodiment 2 (Table 2) in text.md |
| fB | focal length of the second lens | surfaces 3 and 4 | 48.94 | mm | 1.4 | printed | Embodiment 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths printed for single lenses do not belong to the d line of the table but to blue
  light: with the dispersion given by the Abbe numbers they follow at 0.46 um (-51.39 and 48.89).
  With the printed indices they are -52.13 and 50.02. The wavelength is not printed.
- The last thickness is the printed one (1.11). The paraxial image at the d line lies at 1.70, in
  blue light at 1.39.
- The table was read by an AI from the text of the patent and traced before it was taken.
