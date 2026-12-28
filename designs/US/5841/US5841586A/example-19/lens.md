# Small camera lens with a diffractive surface, 3.4 mm, f/2.8

- lens: US5841586A/example-19
- source: US5841586A
- example: embodiment 19
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A small video camera lens of two elements with a diffractive surface. It is the only example in the
patent without a gradient. By Olympus, from the patent "Optical system", which uses lenses whose
index changes with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- The diffractive surface is written the way of the patent: as a very thin layer of index 1000
  (Sweatt model). So a package needs no grating for it. The index of the layer is 1 + 999 times the
  wavelength over 587.56 nm.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter 1.214.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.14), (0, 30.2).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3.9329 | 2.1359 | 1.58423 / 30.49 |  |
| 2 | sphere | 1.9115 | 0 | 1000 / -3.45 |  |
| 3 | even asphere | 1.9114 | 1.5050 | air | diffractive layer |
| 4 | sphere | infinity | 1.3716 | air | stop |
| 5 | sphere | 4.6967 | 3.3378 | 1.69680 / 55.53 |  |
| 6 | even asphere | -2.9928 | 1.8296 | air |  |
| 7 | sphere | infinity | 0.7500 | 1.48749 / 70.21 |  |
| 8 | sphere | infinity | 1.2084 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.1010e-6 | -6.4422e-6 | 0 |
| 6 | 0 | 1.1402e-2 | -9.8667e-5 | 1.5019e-4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.05 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 1.2084 | mm | 0.014 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.001 mm RMS on the axis and 0.004 mm at 0.7 of the field.
