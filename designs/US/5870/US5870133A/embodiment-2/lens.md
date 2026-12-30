# Laser scanning lens with collimator and free-form lens, half field 30 degrees

- lens: US5870133A/embodiment-2
- source: US5870133A
- example: Second embodiment, TABLES 9, 10 and 11, in text.md
- type: laser scanning lens
- elements: 11
- surfaces: sphere, even asphere, toroid or cylinder, tilted and decentered, freeform XY polynomial
- materials: refractive index
- configurations: 1
- object: finite
- half_field_deg: 30
- wavelength_um: 0.78
- reading: AI

## Description

The whole way of the light in a laser printer with one beam, by Minolta, from the laser diode to the
drum. The collimator is set so that its beam runs together slowly. A glass and a plastic cylinder
lens of opposite power make good for the temperature. Three lenses behind the polygon make the scan
even. A long plastic free-form lens near the drum images the face of the polygon onto it and makes
the scan line sharp from end to end; its axis stands 150 mm beside the axis of the other lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius and r² = x² + y². In the patent x is z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object: 1.32 in front of surface 1, the light point of the laser diode. The patent does not print
  this distance; it is calculated so that the light is sharp on the drum along the scan line.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.45 | 1.51118 |  |
| 2 | sphere | infinity | 10.36 | air |  |
| 3 | sphere | -158.756 | 2.5 | 1.82489 |  |
| 4 | even asphere | -12.625 | 49.01 | air |  |
| 5 | toroid | y: infinity, x: 15.335 | 3 | 1.51118 |  |
| 6 | sphere | infinity | 4.07 | air |  |
| 7 | sphere | infinity | 2.2 | 1.51882 |  |
| 8 | toroid | y: infinity, x: 15.565 | 66.92 | air |  |
| 9 | sphere | infinity | 2 | 1.51118 |  |
| 10 | sphere | infinity | 8 | air |  |
| 11 | sphere | infinity | 5 | air | mirror face (the light goes straight on) |
| 12 | sphere | infinity | 2 | 1.51118 |  |
| 13 | sphere | infinity | 26 | air |  |
| 14 | sphere | -103.692 | 9.15 | 1.82489 |  |
| 15 | sphere | infinity | 2 | air |  |
| 16 | sphere | infinity | 12.93 | 1.51118 |  |
| 17 | sphere | -93.325 | 5.22 | air |  |
| 18 | sphere | 987.908 | 15 | 1.51118 |  |
| 19 | sphere | -140.872 | 90.7 | air |  |
| 20 | coordinate break |  | 0 |  | to the axis of the free-form lens |
| 21 | XY polynomial | infinity | 7 | 1.51882 |  |
| 22 | coordinate break |  | 0 |  | back to the axis of the lens |
| 23 | sphere | infinity | 25 | air |  |
| 24 | sphere | infinity | 2 | 1.51118 |  |
| 25 | sphere | infinity | 168 | air |  |
| 26 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.2063517E-05 | 1.6507685E-07 | 7.2666582E-10 | 4.3489896E-12 |

| term | surface 21 |
|---|---|
| K | 0 |
| x^2 y^0 | 0.0072252849 |
| x^0 y^3 | -2.8553171E-06 |
| x^2 y^2 | 3.5899343E-07 |
| x^0 y^4 | 3.9519856E-08 |
| x^0 y^5 | 3.1113506E-10 |
| x^2 y^4 | -2.1322561E-11 |
| x^0 y^6 | -9.3170763E-12 |
| x^0 y^7 | 7.6062437E-14 |
| x^2 y^6 | 9.2404715E-16 |
| x^0 y^8 | -3.0715986E-16 |
| x^0 y^9 | 6.3442733E-19 |
| x^2 y^8 | -3.3573125E-20 |
| x^0 y^10 | -5.3836434E-22 |
| x^2 y^10 | 8.573191E-25 |
| x^2 y^12 | -1.3709605E-29 |
| x^2 y^14 | 1.2245854E-34 |
| x^2 y^16 | -4.6544594E-40 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 20 | 0 | -150 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 150 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length of the cylinder lens of surfaces 5 and 6, across the scan line |  | 30 | mm | 0.3 | printed | text.md, paragraph 110 |
| f_2 | focal length of the cylinder lens of surfaces 7 and 8, across the scan line |  | -30 | mm | 0.3 | printed | text.md, paragraph 110 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term j = 5, i = 0 of the free-form face (y^5) is printed 0.31113506 without a power of ten. It
  is taken as 0.31113506E-9: only then do the terms, which are up to thousands of mm large one by
  one, add up to a face that stays within 3 mm of a plane over its whole length, and only then is
  the light sharp on the drum.
- The text says that the axis of the free-form lens is shifted by 150 mm along the scan line, but
  the table has no row for it. The two coordinate breaks do this. The side (here towards negative y)
  follows from the face, which belongs to y = 0 to 280 mm.
- At the mirror face the light goes straight on here. The field of 30 degrees is a choice. The
  mirror between the free-form lens and the drum is left out.
- Check over the scan of -30 to 30 degrees: along the scan line the focus is within 1.8 mm of the
  drum, across it 3.1 to 8.3 mm behind the drum. The beam lands -143.5 mm and 141.8 mm from the
  middle at the two ends.
- The text gives 16.5 mm as the way from the laser to the collimator lens; the table with the
  calculated distance has 17.13 mm, with 5.45 mm of it in glass. The focal length of the collimator
  is 16.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
