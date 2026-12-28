# Zoom lens 3.2 to 14 mm that zooms by sliding freeform lenses sideways, 7 elements

- lens: US7446946B2/example-2
- source: US7446946B2
- example: second embodiment, tables 12 to 14
- type: zoom lens
- elements: 7
- surfaces: sphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 4 to 8.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a small camera, by Canon, from the patent "Zoom optical system". No lens moves along
the axis. There are two pairs of freeform lenses, and the two lenses of a pair slide sideways in
opposite directions. This changes the power of the pair (the idea of Luis Alvarez), so the first
pair and the last pair together zoom the picture and keep it sharp. Three ordinary lenses stand
between and behind them. The image sensor is 3.6 by 2.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: surface 11, diameter 1.046 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.4), (0, -5.4), (7.1, 0), (7.1, 5.4).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 24, plane.

| position | F-number | y1 | y5 | y14 | y18 | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 8.5 | 0.89952 | -0.89952 | -1.22297 | 1.22297 | 1.046 |
| 2 | 6.4 | 0.49385 | -0.49385 | -0.29356 | 0.29356 | 0.920 |
| 3 | 4 | -0.60408 | 0.60408 | 0.58002 | -0.58002 | 0.902 |

Position 1 is the telephoto end and position 3 the wide end. The y are the shifts of the four freeform lenses. "-y1" is the same number with the other sign.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | infinity | 0.5 | 1.538604 / 65.5527 | surface s1 in the patent |
| 3 | XY polynomial | infinity | 0 | air | surface s2 in the patent |
| 4 | coordinate break |  | 0.3 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0.5 | 1.589647 / 62.0231 | surface s3 in the patent |
| 7 | XY polynomial | infinity | 0 | air | surface s4 in the patent |
| 8 | coordinate break |  | 0.1 |  |  |
| 9 | sphere | 1.402927911 | 0.5 | 1.48749 / 70.4058 | surface s6 in the patent |
| 10 | sphere | 1.170995838 | 0.929661 | air | surface s7 in the patent |
| 11 | sphere | infinity | 0.251098 | air | stop, surface s8 in the patent |
| 12 | sphere | 2.211097943 | 0.5 | 1.48749 / 70.4058 | surface s9 in the patent |
| 13 | sphere | 4.054673214 | 0.819241 | air | surface s10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.6 | 1.62041 / 60.3236 | surface s11 in the patent |
| 16 | XY polynomial | infinity | 0 | air | surface s12 in the patent |
| 17 | coordinate break |  | 0.5 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0.6 | 1.62041 / 60.3236 | surface s13 in the patent |
| 20 | XY polynomial | infinity | 0 | air | surface s14 in the patent |
| 21 | coordinate break |  | 0.2 |  |  |
| 22 | sphere | 5.122688387 | 0.7 | 1.48749 / 70.4058 | surface s15 in the patent |
| 23 | sphere | 18.75820672 | 3 | air | surface s16 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 3 | surface 6 | surface 7 | surface 15 | surface 16 | surface 19 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.44E-01 | 1.41E-01 | 1.02E-01 | 1.71E-01 | 1.19E-02 | -1.00E-01 | -1.61E-01 | -1.11E-01 |
| x^0 y^2 | 7.25E-02 | 8.88E-02 | 4.49E-02 | 6.12E-02 | -2.00E-02 | -4.15E-02 | -5.49E-03 | -2.64E-02 |
| x^2 y^1 | -4.85E-02 | 1.98E-02 | -2.38E-02 | -1.38E-01 | 8.79E-03 | 1.58E-01 | 8.58E-02 | -4.63E-02 |
| x^0 y^3 | -2.17E-02 | 4.58E-04 | 5.69E-03 | -2.26E-02 | 2.91E-02 | 7.74E-02 | 3.23E-02 | -1.02E-02 |
| x^4 y^0 | 2.90E-04 | 1.08E-02 | 2.87E-02 | 3.38E-02 | 2.13E-02 | 6.61E-03 | -2.17E-04 | 1.27E-02 |
| x^2 y^2 | -1.05E-02 | -1.06E-02 | 4.02E-02 | 7.36E-02 | 6.91E-03 | 2.16E-02 | 1.15E-03 | 1.04E-02 |
| x^0 y^4 | -6.26E-03 | -6.74E-03 | 6.07E-03 | 1.06E-02 | 6.76E-03 | 8.72E-03 | -1.21E-02 | -7.90E-03 |
| x^4 y^1 | 1.37E-03 | 6.24E-03 | -3.42E-03 | -2.19E-02 | -2.43E-02 | -2.38E-02 | 2.42E-03 | -2.64E-03 |
| x^2 y^3 | -1.59E-03 | -1.32E-03 | 2.44E-03 | -1.47E-02 | -1.83E-02 | -1.26E-02 | -3.03E-03 | -3.82E-03 |
| x^0 y^5 | 1.22E-03 | 1.68E-03 | 2.35E-04 | -1.41E-03 | -2.34E-03 | -1.55E-03 | -1.63E-03 | -2.20E-03 |
| x^6 y^0 | -4.96E-04 | -7.26E-04 | -1.15E-03 | -1.28E-03 | -6.62E-03 | -1.42E-03 | -2.36E-03 | -9.88E-05 |
| x^4 y^2 | 2.20E-03 | 2.97E-03 | -7.96E-03 | -4.05E-03 | -2.76E-02 | -1.94E-02 | -2.40E-03 | 4.33E-04 |
| x^2 y^4 | 1.95E-03 | 1.47E-03 | -4.75E-03 | -2.46E-03 | -1.06E-02 | -9.10E-03 | -1.78E-04 | -1.01E-04 |
| x^0 y^6 | 5.61E-04 | 6.93E-04 | -4.21E-05 | 5.87E-05 | -2.23E-03 | -2.17E-03 | 9.65E-04 | 7.70E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | y1 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -y1 | 0 | 0 | 0 | tilts first |
| 5 | 0 | y5 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -y5 | 0 | 0 | 0 | tilts first |
| 14 | 0 | y14 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -y14 | 0 | 0 | 0 | tilts first |
| 18 | 0 | y18 | 0 | 0 | 0 | decenter first |
| 21 | 0 | -y18 | 0 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| p1 | power (1 / focal length), mean of x and y | position 1, center of the pupil | 0.0696 | 1/mm | 0.002 | printed | FIG. 27, read from the plot |
| p2 | power (1 / focal length), mean of x and y | position 2, center of the pupil | 0.126 | 1/mm | 0.002 | printed | FIG. 27, read from the plot |
| p3 | power (1 / focal length), mean of x and y | position 3, center of the pupil | 0.3125 | 1/mm | 0.004 | printed | FIG. 27, read from the plot |

## Printed but not compared

- Fans of the blur in FIG. 25 and the distortion grids in FIG. 26. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer.
- Table 12 calls its second column "curvature radius", but the numbers are curvatures: a face with a
  radius of 0.053 mm is not possible in this lens. With curvatures the lens gives the powers of FIG.
  27 within 2 %. So the table here has 1 / the printed number, to 10 digits. The printed ones are,
  for s6, s7, s9, s10, s15 and s16: 0.712795, 0.853974, 0.452264, 0.246629, 0.19521, 0.05331.
- Surface 7: C4 is printed 1.06E-03 and read as 1.06E-02. As printed, the picture at the telephoto
  end is blurred by 0.2 mm. A fit to all three positions gives 1.04E-02.
- The stop diameters are worked out from the F-numbers and the powers.
- The fields are for the telephoto end. For the middle use 9.7 deg in y and 12.8 in x, for the wide
  end 22.9 and 29.4, which follow from the size of the sensor.
- The first embodiment is not in the LensAtlas. As printed it is not sharp. In table 3 the thickness
  of the second lens is 0.1, but 0.5 in the drawing, and the powers still do not agree with FIG. 6.
