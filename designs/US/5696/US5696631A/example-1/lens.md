# Unit magnification lithography lens for 248 nm, NA 0.18

- lens: US5696631A/example-1
- source: US5696631A
- example: Table 1, FIG. 1, in text.md
- type: lithography, lenses
- elements: 5
- surfaces: sphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.18
- wavelength_um: 0.2484
- reading: AI

## Description

A lens that copies a mask at its own size, by Anvik. Ten lenses of fused silica stand symmetrically
around the stop. The long space of 125 mm on both sides leaves room for mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50832.

## System

- Object at a distance of 125 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.18.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -621.447 | 6.8 | SiO2 |  |
| 2 | -123.233 | 0.68 | air |  |
| 3 | 142.712 | 12 | SiO2 |  |
| 4 | -202.829 | 8.37 | air |  |
| 5 | 115.747 | 8.49 | SiO2 |  |
| 6 | 609.474 | 0.5 | air |  |
| 7 | 70.825 | 9.66 | SiO2 |  |
| 8 | 132.376 | 31.158 | air |  |
| 9 | -3051.5 | 12 | SiO2 |  |
| 10 | 31.279 | 4.565 | air |  |
| 11 | infinity | 4.565 | air | stop |
| 12 | -31.279 | 12 | SiO2 |  |
| 13 | 3051.5 | 31.158 | air |  |
| 14 | -132.376 | 9.66 | SiO2 |  |
| 15 | -70.825 | 0.5 | air |  |
| 16 | -609.474 | 8.49 | SiO2 |  |
| 17 | -115.747 | 8.37 | air |  |
| 18 | 202.829 | 12 | SiO2 |  |
| 19 | -142.712 | 0.68 | air |  |
| 20 | 123.233 | 6.8 | SiO2 |  |
| 21 | 621.447 | 125 | air |  |

SiO2 is fused silica with the index 1.50832.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.18 |  | 0.0018 | printed | text |
| image | paraxial image behind the last surface of the table |  | 125 | mm | 0.5 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.18 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives 10.0 mm as the diameter of object and image.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
