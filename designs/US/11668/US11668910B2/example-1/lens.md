# Phone camera lens with seven elements, 6.75 mm F/1.8

- lens: US11668910B2/example-1
- source: US11668910B2
- example: Tables 1 and 2 in text.md
- type: phone camera, wide angle
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.75
- f_number: 1.8
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A main camera lens for phones by Corephotonics with seven plastic elements, from the patent "Low
total track length for large sensor format including seven lenses of +-+-++- refractive powers". It
covers a large image sensor of 12 mm diagonal and is still only 7.3 mm long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.908 | air | aperture stop |
| 2 | 2.331 | 0.965 | 1.54 / 55.9 | asphere |
| 3 | 5.744 | 0.032 | air | asphere |
| 4 | 4.828 | 0.208 | 1.67 / 19.4 | asphere |
| 5 | 3.122 | 0.289 | air | asphere |
| 6 | 5.131 | 0.452 | 1.54 / 55.9 | asphere |
| 7 | 10.834 | 0.11 | air | asphere |
| 8 | infinity | 0.08 | air | plane of a second stop |
| 9 | infinity | 0.383 | air | plane of a second stop |
| 10 | -725.052 | 0.358 | 1.67 / 19.4 | asphere |
| 11 | 39.028 | -0.29 | air | asphere |
| 12 | infinity | 0.76 | air | plane of a second stop |
| 13 | 16.247 | 0.281 | 1.57 / 37.4 | asphere |
| 14 | 17.8 | 0.631 | air | asphere |
| 15 | 3.628 | 0.503 | 1.60 / 28.3 | asphere |
| 16 | 7.205 | 1.295 | air | asphere |
| 17 | -4.684 | 0.369 | 1.54 / 55.9 | asphere |
| 18 | 6.612 | 0.366 | air | asphere |
| 19 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 20 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.153952055015E-04 | 3.225781189994E-03 | -3.567453106673E-03 | 2.302917578753E-03 | -8.380413206944E-04 | 1.587549691314E-04 | -1.259912208006E-05 | 0 | 0 |
| 3 | 0 | -3.165015410476E-02 | 4.7774936031E-02 | -1.977044911782E-02 | -7.539835793055E-03 | 8.908621878599E-03 | -2.643453691046E-03 | 2.668889480651E-04 | 0 | 0 |
| 4 | 0 | -6.356410438283E-02 | 8.127330458349E-02 | -4.332350545104E-02 | 3.309051574584E-03 | 6.24957223696E-03 | -2.361537575311E-03 | 2.608417527042E-04 | 0 | 0 |
| 5 | 0 | -4.509211706931E-02 | 6.242686370658E-02 | -4.989678571742E-02 | 2.866951478555E-02 | -1.081382905166E-02 | 2.683683278764E-03 | -3.174613474523E-04 | 0 | 0 |
| 6 | 0 | -1.246938762879E-02 | 4.20667929903E-03 | 2.997039545874E-03 | -4.355179650739E-03 | 2.929214444939E-03 | -8.610724384597E-04 | 1.214585228481E-04 | 0 | 0 |
| 7 | 0 | -6.824893592778E-03 | -1.122472215222E-02 | 2.515360564075E-02 | -2.856113366891E-02 | 1.831102697456E-02 | -6.121221268693E-03 | 8.564593839595E-04 | 0 | 0 |
| 10 | 0 | -3.542694695867E-02 | 7.876177380276E-03 | -2.537059983981E-02 | 2.780157582097E-02 | -1.680326158444E-02 | 5.176707794515E-03 | -6.410854638891E-04 | 0 | 0 |
| 11 | 0 | -3.00335582945E-02 | 2.21342615349E-03 | -6.509195857685E-03 | 4.725903268757E-03 | -1.955769214972E-03 | 4.157066236215E-04 | -3.127190201092E-05 | 0 | 0 |
| 13 | 0 | -5.093934769146E-02 | 2.663726671486E-02 | -1.960276848963E-02 | 1.06777331968E-02 | -4.549871472385E-03 | 1.149956854046E-03 | -1.521320488584E-04 | 8.593768969862E-06 | 0 |
| 14 | 0 | -7.219521340141E-02 | 3.609627675781E-02 | -2.138868127117E-02 | 1.119517222877E-02 | -4.477912653438E-03 | 1.078880592161E-03 | -1.334787584114E-04 | 6.511825150808E-06 | 0 |
| 15 | 0 | -3.40921237473E-02 | -5.594642425617E-03 | 1.490371828576E-03 | 5.757950643188E-04 | -4.343915875944E-04 | 1.070505345507E-04 | -1.286982436888E-05 | 7.652688722376E-07 | -1.80604536403E-08 |
| 16 | 0 | -6.66032511457E-03 | -1.596295217295E-02 | 6.141478550626E-03 | -1.208749472416E-03 | 9.838882998466E-05 | 5.041076330058E-06 | -1.587373609214E-06 | 1.104909049272E-07 | -2.617233279161E-09 |
| 17 | 0 | -7.550486993713E-02 | 2.282779603756E-02 | -3.450236168816E-03 | 3.398730290653E-04 | -2.264241831964E-05 | 1.001973379706E-06 | -2.775801714992E-08 | 4.241330714245E-10 | -2.565121725223E-12 |
| 18 | 0 | -7.95182028195E-02 | 2.08015341619E-02 | -3.213773833708E-03 | 3.199343175724E-04 | -2.132665677766E-05 | 9.396824110557E-07 | -2.582070262547E-08 | 3.91586223131E-10 | -2.418642973955E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.75 | mm | 0.16 | printed | table 1, with indices of two decimals |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the focal length comes out as 6.90
  instead of 6.75 mm. The printed focal lengths of the single lenses give the full indices 1.5446,
  1.6693, 1.5450, 1.6691, 1.5661, 1.6035, 1.5454; with them the focal length is 6.753 mm and the
  image lies 0.302 mm behind the filter, printed is 0.300. The table keeps the printed indices.
- With these indices rays traced in space at 41 degrees meet 6.00 mm from the axis, spread over a
  few micrometers; the sensor has a half diagonal of 6.0 mm.
- The patent gives the aspheric surfaces as Forbes Q polynomials (Q type 1, strong aspheres) with a
  normalizing radius. They are converted here to the powers of the height; the shape is the same.
- Beyond the clear apertures the surfaces curl back. A ray search that starts at the vertex plane
  can find the wrong crossing for field angles above 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
