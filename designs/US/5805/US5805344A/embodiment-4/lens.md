# Lithography lens for 248 nm, NA 0.6

- lens: US5805344A/embodiment-4
- source: US5805344A
- example: Fourth embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 111.911 from surface 1.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 10.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -640.856 | 25.052 | 1.5084 |  |
| 2 | -201.3946 | 0.916 | air |  |
| 3 | 200.8206 | 55.783 | 1.5084 |  |
| 4 | -426.0199 | 0.848 | air |  |
| 5 | 552.041 | 10.513 | 1.5084 |  |
| 6 | 181.9271 | 18.101 | air |  |
| 7 | -362.9705 | 6.813 | 1.5084 |  |
| 8 | 272.4238 | 31.271 | air |  |
| 9 | -1373.4347 | 11.31 | 1.5084 |  |
| 10 | 231.8733 | 33.558 | air |  |
| 11 | -80.6736 | 11.294 | 1.5084 |  |
| 12 | 561.4486 | 8.395 | air |  |
| 13 | 7776.9451 | 39.474 | 1.5084 |  |
| 14 | -155.3822 | 0.871 | air |  |
| 15 | 578.3969 | 42.753 | 1.5084 |  |
| 16 | -224.712 | 0.865 | air |  |
| 17 | 519.4619 | 27.661 | 1.5084 |  |
| 18 | -585.1361 | 0.865 | air |  |
| 19 | 434.8598 | 21.928 | 1.5084 |  |
| 20 | -1518.847 | 0.865 | air |  |
| 21 | 204.6036 | 23.631 | 1.5084 |  |
| 22 | 817.4877 | 71.724 | air |  |
| 23 | -793.629 | 8.218 | 1.5084 |  |
| 24 | 100.6732 | 25.059 | air |  |
| 25 | -181.6364 | 10.814 | 1.5084 |  |
| 26 | 342.5369 | 53.305 | air |  |
| 27 | -72.578 | 11.116 | 1.5084 |  |
| 28 | 2312.795 | 11.602 | air |  |
| 29 | -301.4732 | 22.614 | 1.5084 |  |
| 30 | -140.243 | 1.296 | air |  |
| 31 | -5376.0587 | 36.747 | 1.5084 |  |
| 32 | -146.2354 | 0.865 | air |  |
| 33 | 641.9743 | 49.864 | 1.5084 |  |
| 34 | -344.209 | 0.865 | air |  |
| 35 | 249.0052 | 27.017 | 1.5084 |  |
| 36 | 1968.103 | 0.865 | air |  |
| 37 | 160.7579 | 28.435 | 1.5084 |  |
| 38 | 341.1087 | 0.867 | air |  |
| 39 | 106.4499 | 70.093 | 1.5084 |  |
| 40 | 73.6346 | 54.9 | air |  |
| 41 | 44.8018 | 16.645 | 1.5084 |  |
| 42 | 96.0196 | 12.413 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12.413 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 31 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 20.0 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
