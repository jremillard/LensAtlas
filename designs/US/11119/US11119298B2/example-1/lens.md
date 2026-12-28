# Infrared lens with a diffractive surface, 2 elements, 12.75 mm, f/1.2

- lens: US11119298B2/example-1
- source: US11119298B2
- example: example 1
- type: infrared lens
- elements: 2
- surfaces: even asphere, diffractive
- materials: silicon, chalcogenide glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.75
- f_number: 1.2
- half_field_deg: 12.05
- wavelength_um: 10
- reading: AI

## Description

A lens for a heat camera, with one spherical element of silicon and one aspheric element of
chalcogenide glass whose front is diffractive. A silicon window protects the sensor. By Kyocera,
from the patent "Infrared imaging lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- The number after the material is its index at 10 um. The patent gives no index at other
  wavelengths.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C12 r¹² in mm at the
  design wavelength of 10 um, first order, so in radians 2π φ / 0.01. At another wavelength λ the
  path is φ λ / 10. A negative C2 focuses. The patent numbers the terms C1 to C6. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 10.62.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.05), (0, 14.94).
- Wavelengths: 10 um. The main one is 10 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 13.681 | 1.50 | silicon 3.4179 |  |
| 2 | sphere | 18.840 | 2.52 | air |  |
| 3 | sphere | infinity | 2.95 | air | stop |
| 4 | even asphere | -8.931 | 4.00 | chalcogenide glass 2.4944 | diffractive |
| 5 | even asphere | -8.801 | 7.64 | air |  |
| 6 | sphere | infinity | 0.50 | silicon 3.4179 | cover glass |
| 7 | sphere | infinity | 0.50 | air | cover glass |
| 8 | sphere | infinity |  |  | image |

The material column gives the name and the index at 10 um.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.58478E+01 | -2.49410E-03 | 2.26339E-05 | 2.18650E-06 | -7.50898E-08 |
| 5 | 0 | 4.72399E-06 | -2.43728E-07 | 2.21796E-08 | 0.00000E+00 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -7.95838E-03 | 2.81755E-03 | -4.70843E-04 | 3.70198E-05 | -1.37553E-06 | 1.94930E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.75 | mm | 0.051 | printed | table 25 |
| f1 | focal length of the first lens | surfaces 1 and 2 | 17.14 | mm | 0.069 | printed | table 25 |
| bf | paraxial focus from surface 7 |  | 0.50 | mm | 0.15 | printed | table 1, last distance |

## Printed but not compared

- The printed last distance is the best focus at full aperture. The paraxial focus is up to 0.13 mm
  away from it, so its tolerance is wider than usual.
- Contrast (MTF) and plots of the aberrations: see the PDF.
- Largest image height 3.41 mm, in the corner of the sensor.
- Index at 8 and 12 um: not printed, so the color error can not be compared.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.003 mm RMS on the axis, 0.010 mm at the side of the picture and 0.012 mm
  in the corner, about as large as a pixel of 0.012 or 0.017 mm.
- The sign of the diffractive terms was tested. With the other sign the spot on the axis is 0.14 mm.
- The printed angle of view is the horizontal one. The corner is calculated from it for a sensor of
  4:3.
- The spot on the axis is for most of the pupil. The rays at its very rim go astray: with them it is
  0.005 mm.
