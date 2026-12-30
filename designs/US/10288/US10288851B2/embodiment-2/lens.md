# Infrared lens, 4 elements, 1.632 mm, f/2

- lens: US10288851B2/embodiment-2
- source: US10288851B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.632
- f_number: 2
- half_field_deg: 41.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.632 mm at f/2, with a
half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.011 | air |  |
| 2 | infinity | -0.011 | air | stop |
| 3 | 0.945 | 0.378 | 1.5275 / 56.000 | asphere |
| 4 | 2.936 | 0.341 | air | asphere |
| 5 | -1.505 | 0.474 | 1.6157 / 23.970 | asphere |
| 6 | -0.577 | 0.149 | air | asphere |
| 7 | -0.564 | 0.456 | 1.5275 / 56.000 | asphere |
| 8 | -0.973 | 0.03 | air | asphere |
| 9 | 1.634 | 0.352 | 1.5275 / 56.000 | asphere |
| 10 | 1.436 | 0.49 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.59616 | 6.1021E-03 | 7.7156E-02 | -6.233E+00 | 5.5739E+01 | -1.8629E+02 | 2.2738E+02 |
| 4 | 26.402 | 1.0125E-01 | -1.8684E-01 | -1.0194E-01 | 1.5587E+00 | 7.8677E+00 | 0 |
| 5 | 1.4962 | -6.2204E-01 | -6.8131E+00 | 4.9522E+01 | -1.471E+02 | 1.6736E+02 | 4.8794E+01 |
| 6 | -0.54963 | -8.6241E-01 | 5.2831E+00 | -2.9583E+01 | 1.2496E+02 | -2.2901E+02 | 1.5713E+02 |
| 7 | -0.52974 | -1.6827E+00 | 3.8521E+00 | 1.7025E+01 | -6.1405E+01 | 7.2037E+01 | -2.5062E+01 |
| 8 | 0.057737 | -1.4091E+00 | 3.9033E+00 | -7.5597E+00 | 1.3112E+01 | -1.5109E+01 | 7.7291E+00 |
| 9 | -86.143 | -6.9176E-03 | -9.2451E-01 | 1.4265E+00 | -8.9919E-01 | 2.7222E-01 | -3.3135E-02 |
| 10 | -21.293 | 5.372E-01 | -1.5079E+00 | 1.5043E+00 | -7.9129E-01 | 2.2164E-01 | -2.6095E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.632 | mm | 0.00979 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5275 in place
  of 1.535, 1.6157 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
