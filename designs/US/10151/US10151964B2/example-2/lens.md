# Eyepiece for an electronic viewfinder, 4 elements, 17.15 mm

- lens: US10151964B2/example-2
- source: US10151964B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.15
- half_field_deg: 20.25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Fujifilm from the patent "Ocular lens and imaging
apparatus". It has 4 elements with 4 aspheric surfaces. The focal length is 17.15 mm, with a half
field of 20.25 degrees.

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
- Half field: 20.25 degrees.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 22 | air | stop |
| 2 | infinity | 1.2 | 1.5168 / 64.20 | plane plate |
| 3 | infinity | 1.8049 | air |  |
| 4 | 12.5039 | 5.9457 | 1.77377 / 47.17 | asphere |
| 5 | 15.7558 | 0.2417 | air | asphere |
| 6 | 19.0109 | 3.6223 | 2.0033 / 28.27 |  |
| 7 | 23.8547 | 0.7201 | air |  |
| 8 | 35.7978 | 1.3934 | 1.95906 / 17.47 |  |
| 9 | 10.2543 | 1.1832 | air |  |
| 10 | 6.852 | 5.2126 | 1.75501 / 51.16 | asphere |
| 11 | 55.1742 | 1.8167 | air | asphere |
| 12 | infinity | 0.5 | 1.49023 / 57.49 | plane plate |
| 13 | infinity | 4.3 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.20 | plane plate |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1 | -6.4758749E-04 | -4.6879007E-06 | -1.7216174E-06 | 1.3775872E-07 | 1.8341242E-08 | 3.3316899E-10 | 1.7102337E-11 | -2.4863308E-12 | -1.8131002E-13 | -1.0890933E-14 | -6.0265626E-16 | -7.3304019E-17 | -5.7581471E-18 | -9.9309827E-19 | -8.4256053E-20 | -3.5169008E-21 | 2.9396086E-22 | 8.1383952E-23 |
| 5 | -1 | -2.30567E-03 | -1.0979667E-04 | 4.4865053E-06 | 4.9639408E-07 | 3.2944914E-08 | 4.739182E-10 | -1.7643251E-11 | -9.0991116E-12 | -7.452854E-13 | -7.0968046E-14 | -4.6564267E-15 | -1.344717E-16 | -2.2454263E-18 | 1.0122925E-18 | 1.5288772E-19 | 1.3192186E-20 | 5.9805412E-22 | -4.0260379E-23 |
| 10 | -1 | -4.1036504E-03 | 1.8808019E-04 | 2.1618001E-05 | -3.3720062E-06 | -2.8686737E-07 | 3.4195433E-09 | 3.1186076E-09 | 4.5822892E-10 | -3.0628931E-12 | -2.498987E-12 | -4.7546368E-13 | -4.0923218E-14 | -1.1551851E-15 | 1.8008993E-15 | 6.9277396E-17 | 3.6505622E-18 | -2.5268603E-19 | -2.3844022E-19 |
| 11 | -1 | -4.3375952E-03 | 7.038301E-04 | -8.0097155E-06 | -4.6901039E-06 | -1.9821059E-07 | -1.3822748E-08 | 2.7480811E-09 | 4.1064813E-10 | 2.7512273E-12 | 1.7261572E-12 | 7.0500673E-14 | -4.237226E-15 | 1.4614083E-15 | -6.8919897E-16 | 8.4838124E-17 | 1.0870412E-17 | 2.3434899E-19 | -3.1083545E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.15 | mm | 0.0686 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 0 | mm | 0.044 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 16 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- The distance from the last plate to the eye point is 22.0000 mm, as in the lens table. The patent
  also prints an eye relief of 24.6 mm: it measures from the last lens, with the plate counted as
  air.
- The patent prints a coefficient KA. The text gives the formula only as a picture. With KA = 1 + K
  (K is the usual conic constant) the lens forms a sharp picture on the display over the whole
  field, with KA = K it does not.
- The table was read by an AI from the text of the patent and traced before it was taken.
