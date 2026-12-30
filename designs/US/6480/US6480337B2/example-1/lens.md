# Eyepiece for a head-worn display with a prism and two reflections, 17.1 mm

- lens: US6480337B2/example-1
- source: US6480337B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 17.1
- half_field_deg: 17.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free-form faces, a sheet of air
in place of the polarizer, a glass wedge and the cover glass of the display. The table runs
backwards, from the eye to the display. By Canon, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and a tilt angle, from the middle of the
  pupil. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.6), (0, -10.6), (14, 0), (14, 10.6), (14,
  -10.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.7140101 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -286.387 | 1.75559 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -60.499 | 5.1938362 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -286.387 | 4.0164863 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.727064 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.2001917 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.4000124 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.7697279 | 1.5163 / 64.1 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.6499423 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.674129 | 1.574 / 55 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 56.951 | 2.9063 | 56.951 | -1.0721e-13 |
| x^0 y^1 | 2.011511E-05 | 4.202288E-05 | 2.011511E-05 | -0.00220784 |
| x^2 y^0 | 0.00124304 | -0.00495016 | 0.00124304 | -0.00959117 |
| x^0 y^2 | -0.00128224 | -0.00119579 | -0.00128224 | -0.0164488 |
| x^2 y^1 | -3.858954E-04 | -1.891016E-04 | -3.858954E-04 | 1.225908E-04 |
| x^0 y^3 | 8.843791E-05 | -2.084150E-05 | 8.843791E-05 | 0.00444894 |
| x^4 y^0 | -2.501000E-06 | -1.921257E-06 | -2.501000E-06 | 2.062271E-05 |
| x^2 y^2 | 5.715843E-06 | 1.439046E-05 | 5.715843E-06 | 7.939281E-05 |
| x^0 y^4 | -1.850837E-06 | 5.054409E-06 | -1.850837E-06 | 2.614431E-05 |
| x^4 y^1 | -2.012675E-07 | -1.313530E-07 | -2.012675E-07 | 7.295000E-06 |
| x^2 y^3 | -9.341000E-09 | -6.885020E-07 | -9.341000E-09 | 1.774000E-06 |
| x^0 y^5 | -1.597750E-08 | -1.086530E-07 | -1.597750E-08 | -1.204170E-04 |
| x^6 y^0 | -1.314090E-10 | 4.700120E-09 | -1.314090E-10 | -1.497590E-06 |
| x^4 y^2 | 2.357055E-09 | 5.778600E-09 | 2.357055E-09 | -8.018100E-07 |
| x^2 y^4 | -2.124015E-09 | 1.162500E-08 | -2.124015E-09 | -3.938100E-07 |
| x^0 y^6 | 1.233921E-09 | -2.974440E-09 | 1.233921E-09 | 2.815050E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -21.0550009 | 4.9 | 0 | 0 | decenter first |
| 4 | 0 | 13.5696796 | 29.68 | 0 | 0 | decenter first |
| 6 | 0 | -12.6586874 | -29.68 | 0 | 0 | decenter first |
| 8 | 0 | 35.1179123 | -62.52 | 0 | 0 | decenter first |
| 10 | 0 | -2.0960584 | -2.59 | 0 | 0 | decenter first |
| 12 | 0 | 0.0005297 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0003052 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0.0002773 | 30.39 | 0 | 0 | decenter first |
| 18 | 0 | -0.0002319 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -0.0002637 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| picture_y | height of the picture in y | from the axial ray of the field (0, -10.6) to that of (0, 10.6), at the image | 6.32 | mm | 0.1 | printed | text, below the table, screen size Ly |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent gives the faces of the prism as a sphere plus Zernike terms (C5, C6, C10 and so on).
  They were multiplied out to powers of x and y; a constant part of the sum was put into the place
  of the face.
- The parts that only light up the display (the illumination lens, the lamp and its polarizer) are
  left out.
- The patent prints the field only in y, 21.2 degrees in all. The field in x is chosen so that the
  picture is 4:3.
- The printed place of the display is not the middle of the picture: the picture lies from y = 0.2
  to 6.6 mm on it. That is 6.4 mm high; the patent prints 6.32 mm.
- One coefficient of surface S3 is printed as "C" without a number, between C5 and C10. It is read
  as C6.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.042 to
  0.120 mm (rms diameter).
- Focal length: the patent prints none for this example. 17.10 mm was traced with a ray close to
  the axial ray (in y it is 16.18 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
