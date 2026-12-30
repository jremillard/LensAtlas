# Wide angle lens for cameras without mirror, 7.804 mm, f/2.06, 110 degrees

- lens: US10302919B2/example-2
- source: US10302919B2
- example: Example 2 in text.md
- type: camera lens, wide angle
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 7.804
- f_number: 2.06
- half_field_deg: 55.0
- wavelength_um: 0.5876
- reading: AI

## Description

Very wide lens with a large aperture for cameras without a mirror. By ANHUI CHANGGENG OPTICS
TECHNOLOGY CO., LTD., from the patent "Mirrorless large-aperture ultra wide-angle lens". The first
group stands still and the second one moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d10 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 7.804 | infinity | 2.06 | 55 | 2.349 | 11.5108 | 1 |
| 2 | 7.797 | 501.3 | 2.06 | 55 | 2.2338 | 11.635 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7512 | 1 | 1.72916 / 54.67 | element 1 |
| 2 | 10.1708 | 2.9515 | air |  |
| 3 | 10.1026 | 1.2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 5.7487 | 2.1752 | air | asphere |
| 5 | 17 | 1 | 1.84666 / 23.78 | element 3 |
| 6 | 10.0437 | 5.4933 | air |  |
| 7 | 37.5129 | 4 | 1.91082 / 35.25 | element 4 |
| 8 | -22.4563 | 1 | 1.497 / 81.61 | element 5 |
| 9 | 11.6151 | 3.5 | 1.62004 / 36.3 | element 6 |
| 10 | -34.0002 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | infinity | 2 | 1.58144 / 40.89 | element 7 |
| 13 | -15.7664 | 0.5 | air |  |
| 14 | -17.4668 | 0.9 | 1.8061 / 33.27 | element 8 |
| 15 | 17.4668 | 0.15 | air |  |
| 16 | 9.2486 | 0.95 | 1.90366 / 31.31 | element 9 |
| 17 | 6.5 | 6 | 1.497 / 81.61 | element 10 |
| 18 | -6.5 | 1 | 1.83481 / 42.72 | element 11 |
| 19 | -12.8414 | 0.15 | air |  |
| 20 | 22.6687 | 4.3 | 1.497 / 81.61 | element 12 |
| 21 | -11.3732 | 2.3839 | air |  |
| 22 | -6.2568 | 1.5 | 1.58313 / 59.46 | element 13, asphere |
| 23 | -7.6026 | d23 | air | asphere |
| 24 | infinity | 2 | 1.5168 / 64.2 | cover glass |
| 25 | infinity | d25 | air | cover glass, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.1652 | -3.65975E-04 | -6.8043E-08 | 1.73728E-08 | -2.4912E-10 | 5.47675E-13 |
| 4 | -0.6213 | -4.95499E-04 | -5.51814E-06 | 9.22181E-08 | -1.30623E-09 | 2.57756E-12 |
| 22 | -0.3809 | 8.76468E-04 | 1.66733E-05 | -4.72333E-07 | 4.40672E-09 | 0 |
| 23 | -4.2074 | -2.30126E-04 | 3.2626E-05 | -6.93548E-07 | 6.56674E-09 | -2.56663E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.804 | mm | 0.02 | printed | Example 2 in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1 | mm | 0.05 | printed | Example 2 in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1 | mm | 0.06 | printed | Example 2 in text.md |
| ratio | focal length of the first group divided by that of the second | position 1 | 3.183 |  | 0.01 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed formula has 1 + K under the root, but the numbers printed as K are 1 + K themselves: K
  here is the printed number minus 1.
- One correction, found by tracing over the field: A8 of surface 22 is printed as -4.72333e-008 and
  taken as -4.72333e-007. Beams at 0, 12, 24 and 36 degrees with 80 percent of the aperture then
  meet within 0.001 to 0.005 mm; with the printed value the blur is 0.02 to 2.7 mm.
- The object distance of position 2 is not printed. 501.3 gives the printed magnification of 0.0153,
  and the image then falls 1.00 behind the last surface (printed 1.00).
- Towards the edge of the field the lens rims cut off part of the beam. The patent does not print
  their diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
