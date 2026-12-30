# Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm

- lens: US9097883B2/example-1
- source: US9097883B2
- example: Numerical Example 1 in text.md
- type: microscope objective, mirrors and lenses
- elements: 24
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
- Stop: surface 26.
- Numerical aperture at the object 0.7.
- Field: object heights up to 14.14.
- Image: surface 44, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 337.13 | 13.7 | 1.8052 / 25.43 | first optical element |
| 2 | sphere | 374.52 | 65.18 | air | first optical element |
| 3 | even asphere | -120.72 | 9.2 | 1.5237 / 60.1 | negative lens |
| 4 | sphere | -213.77 | 8.82 | air | negative lens |
| 5 | sphere | -174.37 | 9.49 | 1.5889 / 35.83 | second optical element |
| 6 | even asphere | -152.43 | -9.49 | mirror | second optical element, silvered ring |
| 7 | sphere | -174.37 | -8.82 | air | second optical element |
| 8 | sphere | -213.77 | -9.2 | 1.5237 / 60.1 | negative lens |
| 9 | even asphere | -120.72 | -65.18 | air | negative lens |
| 10 | sphere | 374.52 | -13.7 | 1.8052 / 25.43 | first optical element |
| 11 | even asphere | 337.13 | 13.7 | mirror | first optical element, silvered ring, light passes the middle of the other face |
| 12 | sphere | 374.52 | 65.18 | air | first optical element |
| 13 | even asphere | -120.72 | 9.2 | 1.5237 / 60.1 | negative lens |
| 14 | sphere | -213.77 | 8.82 | air | negative lens |
| 15 | sphere | -174.37 | 9.49 | 1.5889 / 35.83 | second optical element |
| 16 | even asphere | -152.43 | 3 | air | second optical element |
| 17 | even asphere | 983.84 | 3.61 | 1.804 / 46.58 |  |
| 18 | sphere | -206.61 | 9.98 | air |  |
| 19 | even asphere | -87.23 | 8.91 | 1.7395 / 27.33 |  |
| 20 | sphere | 136.9 | 12.01 | 1.804 / 46.58 |  |
| 21 | sphere | -70.3 | 0.5 | air |  |
| 22 | even asphere | 60.02 | 21.77 | 1.804 / 46.58 |  |
| 23 | sphere | -103.47 | 3.64 | 1.7346 / 27.49 |  |
| 24 | sphere | 106.25 | 13.87 | 1.804 / 46.58 |  |
| 25 | sphere | -115.15 | 35.52 | air |  |
| 26 | sphere | infinity | 0 | air | stop |
| 27 | sphere | 175.99 | 16.45 | 1.8041 / 44.96 |  |
| 28 | sphere | -88.7 | 4.48 | 1.7208 / 27.99 |  |
| 29 | even asphere | -423.28 | 34.79 | air |  |
| 30 | sphere | -291.12 | 20.41 | 1.8044 / 37.17 |  |
| 31 | even asphere | -74.03 | 0.5 | air |  |
| 32 | sphere | 127.61 | 20.29 | 1.804 / 46.58 |  |
| 33 | sphere | -373.57 | 5.61 | air |  |
| 34 | even asphere | -351.62 | 6.26 | 1.7799 / 28.92 |  |
| 35 | sphere | 86.74 | 68.63 | air |  |
| 36 | sphere | -88.66 | 6.6 | 1.5934 / 35.24 |  |
| 37 | sphere | -554.01 | 20.77 | air |  |
| 38 | sphere | -103.78 | 7.72 | 1.6578 / 56.16 |  |
| 39 | even asphere | -170.99 | 4.05 | air |  |
| 40 | sphere | -181.71 | 23.65 | 1.804 / 46.58 |  |
| 41 | sphere | -103.36 | 0.5 | air |  |
| 42 | sphere | 1023.54 | 24.07 | 1.804 / 46.58 |  |
| 43 | even asphere | -289.07 | 10 | air |  |
| 44 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.89E-09 | 1.27E-13 | -7.8E-17 | 1.31E-20 | -2.12E-24 | 1.95E-28 | -6.99E-33 |
| 3 | 0 | 1.13E-07 | 3.42E-12 | 3.37E-16 | -1.64E-20 | 7.19E-25 | 7.88E-29 | -1.02E-32 |
| 6 | 0.36 | 3.06E-08 | 1.1E-12 | 6.41E-17 | 9.78E-22 | 1.14E-25 | 2.56E-30 | 1.33E-34 |
| 9 | 0 | 1.13E-07 | 3.42E-12 | 3.37E-16 | -1.64E-20 | 7.19E-25 | 7.88E-29 | -1.02E-32 |
| 11 | 0 | -9.89E-09 | 1.27E-13 | -7.8E-17 | 1.31E-20 | -2.12E-24 | 1.95E-28 | -6.99E-33 |
| 13 | 0 | 1.13E-07 | 3.42E-12 | 3.37E-16 | -1.64E-20 | 7.19E-25 | 7.88E-29 | -1.02E-32 |
| 16 | 0.36 | 3.06E-08 | 1.1E-12 | 6.41E-17 | 9.78E-22 | 1.14E-25 | 2.56E-30 | 1.33E-34 |
| 17 | 0 | -1.49E-06 | -2.02E-10 | 1.78E-14 | 7.69E-16 | -2.65E-18 | 2.14E-21 | 0 |
| 19 | 0 | 3.95E-06 | -5.28E-09 | 7.87E-12 | -8.77E-15 | 4.76E-18 | -5.26E-29 | 0 |
| 22 | 0 | -2.82E-06 | 1.03E-09 | -1.09E-12 | 9.08E-16 | -4.88E-19 | 1.31E-22 | -1E-26 |
| 29 | 0 | 3.58E-07 | 6.24E-11 | -8.56E-14 | 8.23E-17 | -5.35E-20 | 1.98E-23 | -3.14E-27 |
| 31 | 0 | 2.85E-07 | 4.41E-12 | 1.17E-14 | -2.14E-18 | 6.95E-22 | -1.12E-25 | 1.47E-29 |
| 34 | 0 | -7.58E-10 | -1.02E-10 | 3.93E-14 | -1.53E-17 | 4.61E-21 | -8.62E-25 | 7.52E-29 |
| 39 | 0 | 1.17E-09 | -1.75E-11 | 1.56E-15 | 1.53E-19 | -1.02E-22 | 1.38E-26 | -6.87E-31 |
| 43 | 0 | -5.72E-08 | 7.68E-12 | 7.2E-16 | -4.54E-19 | 7.46E-23 | -5.58E-27 | 1.61E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | printed as 6 times, without sign | 6 |  | 0.01 | printed | Numerical Example 1 in text.md |
| image | paraxial image from the last surface | object 6 in front of surface 1 | 10 | mm | 0.5 | printed | Numerical Example 1 in text.md |
| fG1 | focal length of the first part | surfaces 1 to 16 | 84.676 | mm | 0.1 | printed | Table 4 in text.md |
| fL1 | focal length of the negative lens | surfaces 3 and 4 | -548.227 | mm | 0.2 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 16 are three passes through the same three glass elements: surface 11 is surface 1
  seen from the other side, and so on.
- The radii and spaces are printed with two decimals. The paraxial image therefore lies +0.42 from
  the printed image plane, which is 12 um on the side of the sample. Traced beams meet within about
  0.1 mm (rms) at the image, 0.02 mm at the sample.
- The middle of the beam is blocked: the mirrors leave their middle clear, and a small disc stops
  the light that goes straight through. The patent does not print the size of the disc.
- The table was read by an AI from the text of the patent and traced before it was taken.
