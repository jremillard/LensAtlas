# Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm

- lens: US9097883B2/example-3
- source: US9097883B2
- example: Numerical Example 3 in text.md
- type: microscope objective, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 6
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: AI

## Description

Lens that images a whole slide with a tissue sample at once onto image sensors, six times enlarged,
for digital pathology. By CANON KABUSHIKI KAISHA, from the patent "Catadioptric optical system and
image-pickup apparatus having the same". The light enters through the clear middle of a first glass
element, is reflected by the silvered rim of a second element and by the silvered rim of the first
one, and leaves through the clear middle of the second. A negative lens between them is passed three
times. A second group of lenses images the intermediate image onto the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.7.
- Field: object heights up to 14.14.
- Image: surface 43, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 461.73 | 10 | 1.6031 / 58.77 | first optical element |
| 2 | sphere | 1120.55 | 79.64 | air | first optical element |
| 3 | even asphere | -106.2 | 9 | 1.6541 / 56.52 | negative lens |
| 4 | sphere | -197.77 | 2 | air | negative lens |
| 5 | sphere | -185.42 | 9.67 | 1.8042 / 40.34 | second optical element |
| 6 | even asphere | -152.17 | -9.67 | mirror | second optical element, silvered ring |
| 7 | sphere | -185.42 | -2 | air | second optical element |
| 8 | sphere | -197.77 | -9 | 1.6541 / 56.52 | negative lens |
| 9 | even asphere | -106.2 | -79.64 | air | negative lens |
| 10 | sphere | 1120.55 | -10 | 1.6031 / 58.77 | first optical element |
| 11 | even asphere | 461.73 | 10 | mirror | first optical element, silvered ring, light passes the middle of the other face |
| 12 | sphere | 1120.55 | 79.64 | air | first optical element |
| 13 | even asphere | -106.2 | 9 | 1.6541 / 56.52 | negative lens |
| 14 | sphere | -197.77 | 2 | air | negative lens |
| 15 | sphere | -185.42 | 9.67 | 1.8042 / 40.34 | second optical element |
| 16 | even asphere | -152.17 | 20.3 | air | second optical element |
| 17 | sphere | 64.13 | 4.25 | 1.804 / 46.58 |  |
| 18 | sphere | 189.21 | 5.05 | air |  |
| 19 | even asphere | -83.43 | 7 | 1.706 / 28.56 |  |
| 20 | sphere | 89.39 | 8.41 | 1.7264 / 50.74 |  |
| 21 | sphere | -287.04 | 1 | air |  |
| 22 | sphere | 80.68 | 1.36 | air |  |
| 23 | sphere | 102.32 | 5.62 | 1.804 / 46.58 |  |
| 24 | even asphere | 4255.7 | 7.13 | air |  |
| 25 | even asphere | 54.32 | 18.2 | 1.804 / 46.58 |  |
| 26 | sphere | -169.08 | 38.03 | air |  |
| 27 | sphere | infinity | 0 | air | stop |
| 28 | sphere | 112.01 | 28.58 | 1.6393 / 53.55 |  |
| 29 | sphere | -47.4 | 6 | 1.8052 / 25.43 |  |
| 30 | sphere | 468.82 | 12.65 | air |  |
| 31 | sphere | 299.8 | 30 | 1.8046 / 32.49 |  |
| 32 | even asphere | -76.74 | 0.5 | air |  |
| 33 | sphere | 173.71 | 15 | 1.8043 / 37.45 |  |
| 34 | sphere | -786.95 | 24.66 | air |  |
| 35 | even asphere | -62.97 | 4 | 1.7339 / 27.51 |  |
| 36 | sphere | 206.43 | 35.4 | air |  |
| 37 | sphere | -50.06 | 28.18 | 1.804 / 46.58 |  |
| 38 | sphere | -75.07 | 3 | air |  |
| 39 | sphere | -327.29 | 23.25 | 1.8048 / 29.77 |  |
| 40 | sphere | -134.69 | 6.36 | air |  |
| 41 | sphere | 322.77 | 18.82 | 1.8052 / 25.71 |  |
| 42 | even asphere | 19763.06 | 30.94 | air |  |
| 43 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.93E-09 | 3.1E-13 | -5.79E-18 | 1.82E-21 | -8.43E-26 | -3.48E-29 | 3E-33 |
| 3 | 0 | 5.86E-08 | 4.82E-12 | 6.9E-16 | -1.11E-19 | 2.52E-23 | -2.18E-27 | 1.21E-31 |
| 6 | -0.0545 | 1.46E-08 | 6.21E-13 | 5.96E-17 | -8.74E-21 | 1.34E-24 | -8.48E-29 | 2.92E-33 |
| 9 | 0 | 5.86E-08 | 4.82E-12 | 6.9E-16 | -1.11E-19 | 2.52E-23 | -2.18E-27 | 1.21E-31 |
| 11 | 0 | -1.93E-09 | 3.1E-13 | -5.79E-18 | 1.82E-21 | -8.43E-26 | -3.48E-29 | 3E-33 |
| 13 | 0 | 5.86E-08 | 4.82E-12 | 6.9E-16 | -1.11E-19 | 2.52E-23 | -2.18E-27 | 1.21E-31 |
| 16 | -0.0545 | 1.46E-08 | 6.21E-13 | 5.96E-17 | -8.74E-21 | 1.34E-24 | -8.48E-29 | 2.92E-33 |
| 19 | 0 | 2.47E-06 | -8.65E-10 | 8.3E-13 | -8.02E-16 | 3.3E-19 | 0 | 0 |
| 24 | 0 | 1.96E-06 | 1.79E-10 | 7.72E-14 | -4.13E-17 | 2.58E-20 | 0 | 0 |
| 25 | 0 | -1.68E-06 | 2.39E-10 | -2.18E-13 | 6E-17 | -1.67E-20 | 0 | 0 |
| 32 | 0 | 1.48E-07 | 3.92E-11 | 7.68E-15 | -3.88E-19 | 5.62E-23 | 0 | 0 |
| 35 | 0 | 3.1E-07 | 1.04E-10 | 2.08E-14 | -4.65E-18 | 1.54E-21 | 0 | 0 |
| 42 | 0 | -2.4E-08 | -3.46E-13 | 1.26E-16 | -6.8E-21 | 1.03E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | printed as 6 times, without sign | 6 |  | 0.01 | printed | Numerical Example 3 in text.md |
| image | paraxial image from the last surface | object 6 in front of surface 1 | 30.94 | mm | 0.5 | printed | Numerical Example 3 in text.md |
| fG1 | focal length of the first part | surfaces 1 to 16 | 86.294 | mm | 0.1 | printed | Table 4 in text.md |
| fL1 | focal length of the negative lens | surfaces 3 and 4 | -364.813 | mm | 0.2 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 16 are three passes through the same three glass elements: surface 11 is surface 1
  seen from the other side, and so on.
- The radii and spaces are printed with two decimals. The paraxial image therefore lies -0.45 from
  the printed image plane, which is 13 um on the side of the sample. Traced beams meet within about
  0.1 mm (rms) at the image, 0.02 mm at the sample.
- The middle of the beam is blocked: the mirrors leave their middle clear, and a small disc stops
  the light that goes straight through. The patent does not print the size of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
