# Projection lens with an image inside, 19 elements, 1 mm, f/1.6

- lens: US11067776B2/example-5
- source: US11067776B2
- example: Example 5, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 71
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 8 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.1186 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.9859 | 0.7974 | 1.53158 / 55.08 | asphere |
| 2 | -8.6887 | 3.0932 | air | asphere |
| 3 | 14.8641 | 0.4827 | 1.8919 / 37.13 |  |
| 4 | 4.2155 | 2.3221 | air |  |
| 5 | 1290.2994 | 0.2655 | 1.83481 / 42.72 |  |
| 6 | 4.5932 | 6.3727 | air |  |
| 7 | -45.5827 | 3.4233 | 1.48749 / 70.24 |  |
| 8 | -6.8232 | 0.0675 | air |  |
| 9 | 12.5011 | 0.6059 | 1.84666 / 23.78 |  |
| 10 | 32.7029 | 10.8537 | air |  |
| 11 | 15.4448 | 2.8833 | 1.6516 / 58.55 |  |
| 12 | -6.3403 | 0.2412 | 1.80518 / 25.42 |  |
| 13 | 6.7772 | 3.9547 | 1.497 / 81.61 |  |
| 14 | -8.0446 | 0.1205 | air |  |
| 15 | -8.5655 | 0.89 | 1.51007 / 56.24 | asphere |
| 16 | -6.0276 | 12.577 | air | asphere |
| 17 | 34.8631 | 2.4132 | 1.5168 / 64.20 |  |
| 18 | -19.3546 | 7.2102 | air |  |
| 19 | -12.6681 | 0.8857 | 1.51007 / 56.24 | asphere |
| 20 | -13.6943 | 6.3514 | air | asphere |
| 21 | -7.047 | 1.0125 | 1.51007 / 56.24 | asphere |
| 22 | -7.2466 | 0.4013 | air | asphere |
| 23 | 18.6776 | 1.8415 | 1.83481 / 42.72 |  |
| 24 | -25.2393 | 4.3302 | air |  |
| 25 | -21.568 | 0.2413 | 1.84666 / 23.78 |  |
| 26 | 7.2598 | 1.7329 | 1.6393 / 44.87 |  |
| 27 | -8.7848 | 2.7029 | air |  |
| 28 | infinity | 1.6722 | air | stop |
| 29 | -3.7136 | 0.2704 | 1.801 / 34.97 |  |
| 30 | 7.9848 | 1.4128 | 1.58913 / 61.13 |  |
| 31 | -5.4208 | 0.7274 | air |  |
| 32 | -4958.6277 | 2.3067 | 1.497 / 81.61 |  |
| 33 | -5.4231 | 0.0481 | air |  |
| 34 | 10.5059 | 1.3032 | 1.80518 / 25.42 |  |
| 35 | -116.4855 | 2.0542 | air |  |
| 36 | infinity | 7.3135 | 1.51633 / 64.14 | plane plate |
| 37 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.581108705 | 3.191125186166E-02 | 1.125759620224E-03 | -1.678396921949E-03 | 1.409083328857E-04 | 3.118823059634E-05 | -4.666627061959E-06 | -3.217562625405E-07 | 8.041281518182E-08 | 9.078041646221E-10 | -7.986671151024E-10 | 1.394217060761E-11 | 4.700358094158E-12 | -1.633144397615E-13 | -1.53340547347E-14 | 7.162971745001E-16 | 2.102713882978E-17 | -1.20083321813E-18 | 2.228855132844E-21 |
| 2 | -4.925385987 | 4.024177122305E-02 | -1.548636319752E-02 | 9.150014738207E-03 | -3.369952222948E-03 | 5.73674007898E-04 | -1.923575421673E-05 | -6.942120664994E-06 | 8.549967670911E-07 | -4.789052866331E-08 | 8.170228751305E-09 | -4.261487423365E-10 | -1.240309512106E-10 | 1.898642116837E-12 | 3.857534300795E-12 | -5.312901465011E-13 | 2.958600123134E-14 | -6.83618599405E-16 | 3.446412570987E-18 |
| 15 | -6.000009 | -3.566197948709E-19 | 1.813498517951E-05 | -2.659770971814E-04 | 2.386292320121E-04 | -1.315837244105E-04 | 8.804138825395E-06 | 1.676065226995E-05 | -4.329089855685E-06 | -7.374875622152E-07 | 3.571776914614E-07 | 2.729298373551E-09 | -1.357506751515E-08 | 8.232204502892E-10 | 2.491156246315E-10 | -2.59686211265E-11 | -1.712108758373E-12 | 2.520018173232E-13 | -1.206620682433E-15 |
| 16 | -0.356975379 | -6.885924314129E-19 | 1.520015302533E-03 | 5.408477930993E-04 | -1.777119022806E-04 | -6.240858445333E-05 | 2.623389498716E-05 | 5.22428195885E-06 | -2.619613034492E-06 | -2.766182658687E-07 | 1.575633243026E-07 | 8.924474820683E-09 | -5.68507465931E-09 | -1.700228921193E-10 | 1.203882220147E-10 | 1.7599215815E-12 | -1.375443368287E-12 | -7.653523566702E-15 | 6.533303473367E-15 |
| 19 | 0 | -3.048652390586E-19 | -2.617378131683E-04 | 1.305287633842E-05 | 1.600795087192E-05 | 5.006566592075E-07 | -5.890401920288E-07 | -3.056073937358E-09 | 7.585178096323E-09 | 2.180868091676E-11 | -3.6312622658E-11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | 0 | 1.561540635477E-19 | -3.588483717683E-04 | 7.177408419302E-05 | -1.366088314009E-06 | 1.640560608175E-06 | -5.343308674164E-07 | -5.843309163951E-09 | 6.389080860975E-09 | 3.441038420061E-11 | -2.460275488069E-11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | -3.307182406314E-19 | 1.0962163154E-03 | 4.60724441333E-04 | -7.10802982763E-05 | -3.931319818521E-05 | 1.83348137083E-05 | 8.787951358025E-08 | -1.587371236639E-06 | 1.748514510976E-07 | 6.727778650114E-08 | -1.166936502162E-08 | -1.452816991795E-09 | 3.497746825253E-10 | 1.221918661455E-11 | -5.129646130585E-12 | 5.859905317352E-14 | 2.97800095249E-14 | -1.213686576975E-15 |
| 22 | 0 | 1.227002312338E-18 | 1.113670367786E-03 | 2.607284830089E-04 | -2.73108920995E-05 | -1.076472043903E-05 | 3.013082941068E-06 | 6.70133705514E-07 | -3.339023731308E-07 | -3.408080523958E-08 | 2.100970546092E-08 | 9.506233242513E-10 | -7.640389420509E-10 | -1.318101050281E-11 | 1.622541958293E-11 | 7.5407641622E-14 | -1.856812903736E-13 | -5.916550143857E-17 | 8.776679155271E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
