# Unit magnification lithography lens for 248 nm, NA 0.18

- lens: US5696631A/example-2
- source: US5696631A
- example: Table 2, FIG. 3, in text.md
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
| 1 | -607.544 | 6 | SiO2 |  |
| 2 | -122.166 | 0.5 | air |  |
| 3 | 359.37 | 11.752 | SiO2 |  |
| 4 | -267.589 | 3.4 | air |  |
| 5 | 105.008 | 14 | SiO2 |  |
| 6 | -351.306 | 0.5 | air |  |
| 7 | 73.423 | 6.469 | SiO2 |  |
| 8 | 147.734 | 35.243 | air |  |
| 9 | -532.703 | 13.874 | SiO2 |  |
| 10 | 32.569 | 4.5 | air |  |
| 11 | infinity | 4.5 | air | stop |
| 12 | -32.569 | 13.874 | SiO2 |  |
| 13 | 532.703 | 35.243 | air |  |
| 14 | -147.734 | 6.469 | SiO2 |  |
| 15 | -73.423 | 0.5 | air |  |
| 16 | 351.306 | 14 | SiO2 |  |
| 17 | -105.008 | 3.4 | air |  |
| 18 | 267.589 | 11.752 | SiO2 |  |
| 19 | -359.37 | 0.5 | air |  |
| 20 | 122.166 | 6 | SiO2 |  |
| 21 | 607.544 | 125 | air |  |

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
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
