# Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm

- lens: US9097883B2/example-2
- source: US9097883B2
- example: Numerical Example 2 in text.md
- type: microscope objective, mirrors and lenses
- elements: 23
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
- Stop: surface 29.
- Numerical aperture at the object 0.7.
- Field: object heights up to 14.14.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 390.58 | 10 | 1.8052 / 25.43 | first optical element |
| 2 | sphere | 432.37 | 81.29 | air | first optical element |
| 3 | even asphere | -119.76 | 9 | 1.5087 / 56.98 | negative lens |
| 4 | sphere | -241.63 | 6.54 | air | negative lens |
| 5 | sphere | -195.4 | 9 | 1.7726 / 48.08 | second optical element |
| 6 | even asphere | -163.28 | -9 | mirror | second optical element, silvered ring |
| 7 | sphere | -195.4 | -6.54 | air | second optical element |
| 8 | sphere | -241.63 | -9 | 1.5087 / 56.98 | negative lens |
| 9 | even asphere | -119.76 | -81.29 | air | negative lens |
| 10 | sphere | 432.37 | -10 | 1.8052 / 25.43 | first optical element |
| 11 | even asphere | 390.58 | 10 | mirror | first optical element, silvered ring, light passes the middle of the other face |
| 12 | sphere | 432.37 | 81.29 | air | first optical element |
| 13 | even asphere | -119.76 | 9 | 1.5087 / 56.98 | negative lens |
| 14 | sphere | -241.63 | 6.54 | air | negative lens |
| 15 | sphere | -195.4 | 9 | 1.7726 / 48.08 | second optical element |
| 16 | even asphere | -163.28 | 3 | air | second optical element |
| 17 | even asphere | -586.62 | 4 | 1.804 / 46.58 |  |
| 18 | sphere | -192.54 | 4.92 | air |  |
| 19 | even asphere | -95.85 | 6.07 | 1.6264 / 32.71 |  |
| 20 | sphere | 80.99 | 12.2 | 1.7053 / 52.19 |  |
| 21 | sphere | -79.05 | 1.34 | air |  |
| 22 | even asphere | 77.57 | 14.24 | 1.804 / 46.58 |  |
| 23 | sphere | -75.54 | 4 | 1.5861 / 36.24 |  |
| 24 | sphere | 308.44 | 9.36 | 1.804 / 46.58 |  |
| 25 | sphere | -158.65 | 29.41 | air |  |
| 26 | sphere | 260.65 | 13.44 | 1.7022 / 52.41 |  |
| 27 | sphere | -59 | 4 | 1.8052 / 25.43 |  |
| 28 | even asphere | -84.22 | 8 | air |  |
| 29 | sphere | infinity | 52.04 | air | stop |
| 30 | sphere | 2550.04 | 22.62 | 1.7977 / 46.86 |  |
| 31 | even asphere | -82.71 | 0.5 | air |  |
| 32 | sphere | 154.2 | 13.22 | 1.8043 / 38.54 |  |
| 33 | sphere | 1196.56 | 20.48 | air |  |
| 34 | even asphere | -244.57 | 6 | 1.717 / 28.58 |  |
| 35 | sphere | 94.75 | 59.28 | air |  |
| 36 | sphere | -65.02 | 10 | 1.5502 / 42.95 |  |
| 37 | even asphere | 699.95 | 9.25 | air |  |
| 38 | sphere | -432.81 | 35 | 1.804 / 46.58 |  |
| 39 | sphere | -104.32 | 0.5 | air |  |
| 40 | sphere | -22758.34 | 25.3 | 1.8041 / 43.7 |  |
| 41 | even asphere | -287.63 | 10 | air |  |
| 42 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.82E-09 | -9.57E-14 | -1.01E-17 | 1.31E-22 | -1.53E-25 | 2.39E-29 | -1.04E-33 |
| 3 | 0 | 7.48E-08 | 4.86E-12 | 1.54E-16 | 1.79E-21 | 1.27E-24 | -9.92E-29 | 3.62E-33 |
| 6 | 0.354 | 2.22E-08 | 8.79E-13 | 2.9E-17 | 9.81E-22 | 7.86E-26 | -1.81E-30 | 1.52E-34 |
| 9 | 0 | 7.48E-08 | 4.86E-12 | 1.54E-16 | 1.79E-21 | 1.27E-24 | -9.92E-29 | 3.62E-33 |
| 11 | 0 | -6.82E-09 | -9.57E-14 | -1.01E-17 | 1.31E-22 | -1.53E-25 | 2.39E-29 | -1.04E-33 |
| 13 | 0 | 7.48E-08 | 4.86E-12 | 1.54E-16 | 1.79E-21 | 1.27E-24 | -9.92E-29 | 3.62E-33 |
| 16 | 0.354 | 2.22E-08 | 8.79E-13 | 2.9E-17 | 9.81E-22 | 7.86E-26 | -1.81E-30 | 1.52E-34 |
| 17 | 0 | -3.6E-06 | -9.38E-10 | 1.4E-12 | -1.57E-15 | 1.96E-18 | -2.7E-33 | -1.75E-24 |
| 19 | 0 | 7.53E-06 | -4.06E-09 | 2.99E-12 | -1.77E-15 | -6.32E-19 | -1.68E-34 | 1.73E-24 |
| 22 | 0 | -3.34E-06 | 1.42E-09 | -1.56E-12 | 1.18E-15 | -5.35E-19 | 3.14E-23 | 5.11E-26 |
| 28 | 0 | 1.13E-07 | 2.12E-11 | -1.26E-16 | -4.38E-18 | 6.5E-21 | 1.59E-24 | -2.42E-27 |
| 31 | 0 | 2.94E-07 | 2.33E-11 | 3.36E-15 | 1.01E-19 | 3.47E-23 | -1.47E-27 | 1.22E-30 |
| 34 | 0 | -2.57E-09 | -3E-11 | 1.16E-14 | -3.85E-18 | 1.13E-21 | -2.72E-25 | 3.1E-29 |
| 37 | 0 | -9.41E-08 | 4.24E-12 | 1.97E-15 | -6.89E-19 | 1.25E-22 | -1.25E-26 | 5.35E-31 |
| 41 | 0 | -8.24E-08 | 1.57E-12 | 8.65E-16 | -2.47E-19 | 2.63E-23 | -1.45E-27 | 3.39E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | printed as 6 times, without sign | 6 |  | 0.01 | printed | Numerical Example 2 in text.md |
| image | paraxial image from the last surface | object 6 in front of surface 1 | 10 | mm | 0.5 | printed | Numerical Example 2 in text.md |
| fG1 | focal length of the first part | surfaces 1 to 16 | 90.963 | mm | 0.1 | printed | Table 4 in text.md |
| fL1 | focal length of the negative lens | surfaces 3 and 4 | -478.688 | mm | 0.2 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 16 are three passes through the same three glass elements: surface 11 is surface 1
  seen from the other side, and so on.
- The radii and spaces are printed with two decimals. The paraxial image therefore lies +0.16 from
  the printed image plane, which is 5 um on the side of the sample. Traced beams meet within about
  0.1 mm (rms) at the image, 0.02 mm at the sample.
- The middle of the beam is blocked: the mirrors leave their middle clear, and a small disc stops
  the light that goes straight through. The patent does not print the size of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
