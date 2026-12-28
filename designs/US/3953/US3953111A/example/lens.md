# Wide-angle lens that magnifies the middle, with three spline surfaces, f/5.6

- lens: US3953111A/example
- source: US3953111A
- example: the lens of FIG. 6 and 7
- type: wide-angle lens
- elements: 8
- surfaces: sphere, cubic spline
- materials: SK16 and F2
- configurations: 1
- object: infinity
- focal_length_mm: 50.8
- f_number: 5.6
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by McDonnell Douglas from 1976 for a television link that copies the human eye. The middle of
the picture is strongly magnified, and the rim is squeezed together. So a normal camera shows the
middle in fine detail and still sees far to the sides. Three big lenses in front, coupled with oil,
bend the picture. Four small lenses make the image, and the last one makes it flat. Three surfaces
fit no formula. The patent gives them as cubic splines, point by point.

## Conventions

- Lengths in inch. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Cubic spline: a surface that is round about the axis. Its sag at the distance rho from the axis,
  between rho(i-1) and rho(i) with h = rho(i) - rho(i-1), is M(i-1) (rho(i) - rho)³ / (6h) + M(i)
  (rho - rho(i-1))³ / (6h) + (sag(i-1) - M(i-1) h²/6) (rho(i) - rho) / h + (sag(i) - M(i) h²/6) (rho
  - rho(i-1)) / h. M is the second derivative of the sag. The surface ends at the last rho.

## System

- Object at infinity.
- Entrance pupil diameter 0.357.
- Stop: surface 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.1), (0, 12.2), (0, 23.5), (0, 34.3).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cubic spline | 2.7434917516920483 | 0.401 | 1.62041 / 60.27 | radius at the center only |
| 2 | sphere | 2.90 | 0.801 | 1.62004 / 36.25 |  |
| 3 | cubic spline | 1.4578084008250027 | 0.801 | 1.62041 / 60.27 | radius at the center only |
| 4 | sphere | 2.183 | 6.499 | air |  |
| 5 | sphere | -0.4749 | 0.096 | 1.62004 / 36.25 |  |
| 6 | sphere | -0.545 | 0.0018 | air |  |
| 7 | sphere | 0.7876 | 0.375 | 1.62041 / 60.27 |  |
| 8 | sphere | -0.669 | 0.078 | air | stop |
| 9 | sphere | -0.4539 | 0.041 | 1.62004 / 36.25 |  |
| 10 | sphere | 0.565 | 0.13 | 1.62041 / 60.27 |  |
| 11 | sphere | -1.143 | 0.533 | air |  |
| 12 | cubic spline | -0.6282784354107779 | 0.17 | 1.62041 / 60.27 | radius at the center only |
| 13 | sphere | -0.8341 | 0.1217 | air |  |
| 14 | sphere | infinity |  | air | image |

SK16 and F2 are Schott glasses. Index / Abbe number are the ones printed in the patent.

| spline | surface 1 | surface 3 | surface 12 |
|---|---|---|---|
| rho(0) | 0.0000000 | 0.0000000 | 0.0000000 |
| rho(1) | 1.0780200 | 0.7222734 | 0.0825000 |
| rho(2) | 2.1560400 | 1.4444546 | 0.1650000 |
| rho(3) | 3.2340801 | 2.1668202 | 0.2475000 |
| rho(4) | 3.6360801 | 2.4760010 | 0.3300000 |
| rho(5) |  |  | 0.4010000 |
| rho(6) |  |  | 0.5000000 |
| sag(0) | 0.0000000 | 0.0000000 | 0.0000000 |
| sag(1) | 0.2108668 | 0.1795877 | -0.0029324 |
| sag(2) | 0.8554116 | 0.7202623 | -0.0041130 |
| sag(3) | 1.7838662 | 1.4361922 | -0.0004761 |
| sag(4) | 1.9775600 | 1.6027882 | 0.0065340 |
| sag(5) |  |  | 0.0100000 |
| sag(6) |  |  | 0.0100000 |
| M(0) | 0.3644990 | 0.6859612 | -1.5916510 |
| M(1) | 0.3596961 | 0.6935749 | 0.5983017 |
| M(2) | 0.4358774 | 0.6937277 | 0.7436587 |
| M(3) | -0.6375478 | -1.4543979 | 0.6856855 |
| M(4) | -2.1376087 | -0.6921574 | -0.5200549 |
| M(5) |  |  | 0.0000000 |
| M(6) |  |  | 0.0000000 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | close to the axis | 2 | inch | 0.02 | printed | the drawn numbers are for F = 2, see the notes |
| y5.1 | image height of the chief ray, without sign | field (0, 5.1) | 0.1074 | inch | 0.025 | printed | table in FIG. 4: 0.3 of the largest image height, which is half of 0.358 F |
| y12.2 | image height of the chief ray, without sign | field (0, 12.2) | 0.1790 | inch | 0.025 | printed | table in FIG. 4: 0.5 of the largest image height, which is half of 0.358 F |
| y23.5 | image height of the chief ray, without sign | field (0, 23.5) | 0.2506 | inch | 0.025 | printed | table in FIG. 4: 0.7 of the largest image height, which is half of 0.358 F |
| y34.3 | image height of the chief ray, without sign | field (0, 34.3) | 0.2864 | inch | 0.025 | printed | table in FIG. 4: 0.8 of the largest image height, which is half of 0.358 F |

## Printed but not compared

- The table in FIG. 4 up to 90 degrees. The light of its last two lines, 52.4 and 90 degrees, does
  not pass.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the middle of each printed range, the focal length comes out as 2.004, and the light
  of fields up to 40 degrees meets in points of less than 0.002 in both directions of the drawing
  plane. So the numbers fit together very well.
- The patent prints most radii and thicknesses as narrow ranges, in units of the focal length F. The
  middle of each range is used here, times 2.
- The splines are printed as plain numbers. They fit F = 2: the radius at the center of the three
  surfaces is 1/M(0), and the patent prints it as 1.37 F, 0.729 F and 0.314 F. The patent does not
  name the unit. It is taken as inch here.
- The patent calls M the "slope derivative". It is the second derivative of the sag. With that the
  slope has no steps where two pieces meet. In the printed formula a division by h_i is missing in
  the last bracket. It should read (X_i - M_i h_i²/6) (rho - rho_i-1) / h_i.
- The text says twice that surface R13 is a spline, but the table and the drawing show that it is
  R12.
- The patent promises 80 degrees to each side. With these numbers the light passes only up to about
  45 degrees, where it reaches the rim of the first spline. The image heights are 4 to 10 % larger
  than the table in FIG. 4 says. The reason is not known.
- The patent says that the stop is in the second group, but not where. Surface R8 is used here. The
  distance to the image is not printed. It was worked out for the sharpest picture.
- So the expected values `y5.1`, `y12.2`, `y23.5` and `y34.3` are doubtful.
