# Lithography lens with a concave mirror and two images for 193 nm, NA 0.5

- lens: US5861997A/embodiment-1
- source: US5861997A
- example: First embodiment, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.5
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon, all of fused silica. A first
group makes an image near a beam splitter. A concave mirror behind a few lenses makes a second
image, and a third group focuses it on the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.561.

## System

- Object at a distance of 34.6 from surface 1.
- Stop: surface 48.
- Numerical aperture at the object 0.125.
- Field: object heights up to 60.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 107.95 | 30 | SiO2 |  |
| 2 | sphere | 93.49 | 60 | air |  |
| 3 | sphere | -64.39 | 30 | SiO2 |  |
| 4 | sphere | -80.34 | 31.2 | air |  |
| 5 | sphere | 1879.66 | 42 | SiO2 |  |
| 6 | sphere | -234.73 | 7.2 | air |  |
| 7 | sphere | 1112.81 | 30 | SiO2 |  |
| 8 | sphere | -209.18 | 6 | air |  |
| 9 | sphere | 655.92 | 13.5 | SiO2 |  |
| 10 | sphere | 129.99 | 37.5 | air |  |
| 11 | sphere | -80.54 | 12 | SiO2 |  |
| 12 | sphere | -161.37 | 9 | air |  |
| 13 | sphere | 212.17 | 36 | SiO2 |  |
| 14 | sphere | -235.3 | 186 | air |  |
| 15 | sphere | 999.87 | 27 | SiO2 |  |
| 16 | sphere | -175.63 | 3 | air |  |
| 17 | sphere | 203.15 | 18 | SiO2 |  |
| 18 | sphere | -3006.49 | 21.3 | air |  |
| 19 | sphere | -94.09 | 18 | SiO2 |  |
| 20 | sphere | 282.07 | 30.6 | air |  |
| 21 | sphere | 7834.8 | 33 | SiO2 |  |
| 22 | sphere | -111.27 | 3 | air |  |
| 23 | sphere | 103.8 | 30 | SiO2 |  |
| 24 | sphere | -6760.25 | 78.5 | air |  |
| 25 | sphere | infinity | 82.5 | SiO2 |  |
| 26 | sphere | infinity | 162.3 | air |  |
| 27 | sphere | -76.86 | 7.5 | SiO2 |  |
| 28 | sphere | -189.23 | 10.5 | air |  |
| 29 | sphere | -126.03 | -10.5 | mirror | concave mirror |
| 30 | sphere | -189.23 | -7.5 | SiO2 |  |
| 31 | sphere | -76.86 | -162.3 | air |  |
| 32 | sphere | infinity | -41.2 | SiO2 |  |
| 33 | sphere | infinity | 0 | air |  |
| 34 | sphere | infinity | -41.2 | SiO2 |  |
| 35 | sphere | infinity | -7.1 | air |  |
| 36 | sphere | -412.21 | -18 | SiO2 |  |
| 37 | sphere | 151.48 | -3 | air |  |
| 38 | sphere | -90.81 | -24 | SiO2 |  |
| 39 | sphere | -422.76 | -7.2 | air |  |
| 40 | sphere | -1244.69 | -9 | SiO2 |  |
| 41 | sphere | -90.94 | -12 | air |  |
| 42 | sphere | -753.18 | -19.2 | SiO2 |  |
| 43 | sphere | 187.5 | -29.7 | air |  |
| 44 | sphere | -318.3 | -18 | SiO2 |  |
| 45 | sphere | 383.26 | -3 | air |  |
| 46 | sphere | -167.48 | -18 | SiO2 |  |
| 47 | sphere | 2492.32 | -27.3 | air |  |
| 48 | sphere | 113.03 | -16.8 | SiO2 |  |
| 49 | sphere | 139.99 | -36.6 | air |  |
| 50 | sphere | 125.26 | -24.6 | SiO2 |  |
| 51 | sphere | 135.38 | -1.5 | air |  |
| 52 | sphere | 454.54 | -24.6 | SiO2 |  |
| 53 | sphere | 142.46 | -9 | air |  |
| 54 | sphere | 82.96 | -18 | SiO2 |  |
| 55 | sphere | 107.78 | -1.5 | air |  |
| 56 | sphere | -394.38 | -30 | SiO2 |  |
| 57 | sphere | 157.74 | -1.5 | air |  |
| 58 | sphere | -63.96 | -17.1 | SiO2 |  |
| 59 | sphere | -47.02 | -3 | air |  |
| 60 | sphere | -47.29 | -30 | SiO2 |  |
| 61 | sphere | -151.47 | -1.5 | air |  |
| 62 | sphere | -55.43 | -11.4 | SiO2 |  |
| 63 | sphere | -47.29 | -19.9 | air |  |
| 64 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.561. A mirror sends the light back into the material in front
of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.5 |  | 0.005 | printed | text |
| image | paraxial image behind the last surface of the table |  | -19.9 | mm | 0.5 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the stop of the third group near the front of the lens L37, surface 48. It
  names a second place at the Fourier plane of the first group, between the lenses L17 and L18.
- The thicknesses are printed with one decimal only. Random changes inside the last digit give the
  same path difference of one to two wavelengths, so the table is right as far as it goes.
- The patent lists helper planes for the turn of the light. They are left out, and the mirror and
  the way back have their signs here.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.5 at the image is printed. The one at the object is this times
  the magnification.
- Field: printed as the object height.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.7
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
