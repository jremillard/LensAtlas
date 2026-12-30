# Eyepiece for an electronic viewfinder, 5 elements, 17.22 mm

- lens: US10151964B2/example-1
- source: US10151964B2
- example: Example 1, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.22
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Fujifilm from the patent "Ocular lens and imaging
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 17.22 mm, with a half
field of 20.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Half field: 20.2 degrees.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | stop |
| 2 | infinity | 1.2 | 1.5168 / 64.20 | plane plate |
| 3 | infinity | 1.53 | air |  |
| 4 | 21.3347 | 3.04 | 1.85023 / 40.10 | asphere |
| 5 | 31.4905 | 0.1 | air | asphere |
| 6 | 16.7834 | 5.83 | 1.881 / 40.14 |  |
| 7 | 114.507 | 0.1 | air |  |
| 8 | 27.7591 | 2.42 | 1.95375 / 32.32 |  |
| 9 | 54.3794 | 0.15 | air |  |
| 10 | 64.3622 | 0.9 | 1.95906 / 17.47 |  |
| 11 | 9.7952 | 1.97 | air |  |
| 12 | 12.8191 | 3.76 | 1.85023 / 40.10 | asphere |
| 13 | 210.5311 | 1.67 | air | asphere |
| 14 | infinity | 0.5 | 1.49023 / 57.49 | plane plate |
| 15 | infinity | 4.3 | air |  |
| 16 | infinity | 0.7 | 1.5168 / 64.20 | plane plate |
| 17 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -4.089114 | 2.133039E-04 | -4.5885372E-05 | -7.1252053E-06 | 1.9792862E-06 | -4.8283502E-07 | 2.9628085E-07 | -8.5217739E-08 | 1.1458939E-08 | -6.3512527E-10 | -1.3415704E-11 | 3.6412033E-12 | -1.7549968E-13 | 2.8412542E-15 |
| 5 | -2.3962273 | 2.0254941E-04 | -2.3775663E-05 | -2.8834248E-05 | 6.4708753E-06 | 9.3856184E-08 | -1.8743377E-07 | 2.6725193E-08 | -1.689637E-09 | 1.3470699E-11 | 1.141096E-11 | -1.5721213E-12 | 9.4898499E-14 | -2.1760689E-15 |
| 12 | 0.5264437 | 6.9001382E-04 | -4.4872411E-04 | 1.3517147E-04 | -2.2104101E-05 | 1.1235421E-06 | -1.2429093E-07 | 1.0123658E-07 | -1.9900956E-08 | 1.8696891E-09 | -2.4809478E-10 | 4.2766155E-11 | -3.7449516E-12 | 1.190137E-13 |
| 13 | 187.08762 | 1.3054716E-03 | -5.9812109E-04 | -1.4011387E-06 | 1.0978643E-04 | -5.0448964E-05 | 1.19187E-05 | -2.0393057E-06 | 3.892908E-07 | -8.2521157E-08 | 1.321871E-08 | -1.321928E-09 | 7.3446362E-11 | -1.7401987E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.22 | mm | 0.0689 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 0 | mm | 0.045 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 18 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- The distance from the last plate to the eye point is 23.0000 mm, as in the lens table. The patent
  also prints an eye relief of 25.32 mm: it measures from the last lens, with the plate counted as
  air.
- The patent prints a coefficient KA. The text gives the formula only as a picture. With KA = 1 + K
  (K is the usual conic constant) the lens forms a sharp picture on the display over the whole
  field, with KA = K it does not.
- The table was read by an AI from the text of the patent and traced before it was taken.
