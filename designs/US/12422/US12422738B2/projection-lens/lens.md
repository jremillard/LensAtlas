# Projection lens with an image inside, 20 elements, 1 mm, f/1.91

- lens: US12422738B2/projection-lens
- source: US12422738B2
- example: Projection lens, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.91
- half_field_deg: 69.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Projection apparatus". It has 20
elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.91, with a half field of 69.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 193.41 from surface 1.
- Stop: surface 31.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.226 | 0.74 | 1.53158 / 55.1 | asphere |
| 2 | -14.483 | 1.67 | air | asphere |
| 3 | 10.974 | 0.39 | 1.83481 / 42.7 |  |
| 4 | 5.687 | 1.43 | air |  |
| 5 | 10.055 | 0.3 | 1.91082 / 35.3 |  |
| 6 | 4.228 | 2.51 | air |  |
| 7 | -15.278 | 0.23 | 1.72916 / 54.7 |  |
| 8 | 7.674 | 5.23 | air |  |
| 9 | 28.299 | 1.24 | 1.8061 / 33.3 |  |
| 10 | -13.124 | 0.64 | air |  |
| 11 | 12.658 | 0.47 | 1.84666 / 23.8 |  |
| 12 | 19.874 | 9.22 | air |  |
| 13 | 12.014 | 1.72 | 1.497 / 81.6 |  |
| 14 | -12.014 | 0.25 | air |  |
| 15 | 24.861 | 2.35 | 1.6779 / 55.3 |  |
| 16 | -4.892 | 0.23 | 1.80518 / 25.5 |  |
| 17 | 4.892 | 2.49 | 1.497 / 81.6 |  |
| 18 | -12.051 | 0.75 | air |  |
| 19 | -7.151 | 0.94 | 1.51007 / 56.2 | asphere |
| 20 | -5.35 | 4.41 | air | asphere |
| 21 | 22.906 | 1.33 | 1.84666 / 23.8 |  |
| 22 | -34.775 | 1.72 | air |  |
| 23 | infinity | 15.83 | air |  |
| 24 | -64.712 | 0.33 | 1.8061 / 33.3 |  |
| 25 | 9.242 | 3.04 | 1.63854 / 55.4 |  |
| 26 | -12.612 | 0.17 | air |  |
| 27 | 8.776 | 2.05 | 1.6968 / 55.5 |  |
| 28 | infinity | 4.79 | air |  |
| 29 | 4.673 | 0.17 | 1.5927 / 35.3 |  |
| 30 | 3.403 | 1.98 | air |  |
| 31 | infinity | 1.89 | air | stop |
| 32 | -3.034 | 0.17 | 1.80518 / 25.5 |  |
| 33 | 12.611 | 1.11 | 1.59282 / 68.6 |  |
| 34 | -4.838 | 0.03 | air |  |
| 35 | -57.476 | 2.24 | 1.497 / 81.6 |  |
| 36 | -4.717 | 1.15 | air |  |
| 37 | 13.843 | 0.96 | 1.92286 / 20.9 |  |
| 38 | -27.294 | 3.29 | air |  |
| 39 | infinity | 6.78 | 1.51633 / 64.1 | plane plate |
| 40 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.5463783 | 2.0188634E-02 | 3.0478107E-03 | -1.6698075E-03 | 1.1542942E-04 | 3.2492229E-05 | -4.2531025E-06 | -4.4240382E-07 | 8.2458321E-08 | 4.2880382E-09 | -1.0095171E-09 | -3.92891E-11 | 9.1888923E-12 | 2.8547071E-13 | -6.0738874E-14 | -1.0586871E-15 | 2.3574437E-16 | 1.1161198E-18 | -3.6582153E-19 |
| 2 | -70.382468 | 3.1358694E-02 | -2.9896469E-02 | 3.6772078E-02 | -2.9908896E-02 | 1.6669831E-02 | -6.627516E-03 | 1.9146829E-03 | -4.0534017E-04 | 6.2888677E-05 | -7.0778056E-06 | 5.6299446E-07 | -2.9976192E-08 | 9.4894364E-10 | -1.2862398E-11 | 1.5165433E-14 | -4.6702764E-15 | -3.1901302E-17 | 1.042364E-17 |
| 19 | -1.42607564 | -5.0945452E-03 | 1.311856E-02 | -5.6112173E-03 | -1.6330754E-03 | 2.4342264E-03 | -3.4232296E-04 | -4.5272672E-04 | 1.5449186E-04 | 3.7074546E-05 | -2.3378235E-05 | -2.0299221E-07 | 1.7281377E-06 | -1.7564081E-07 | -5.9700627E-08 | 1.1131941E-08 | 5.4474267E-10 | -2.1807038E-10 | 1.042467E-11 |
| 20 | -0.4076197 | -4.0495354E-03 | 1.2059833E-02 | -3.710238E-03 | -6.4465878E-04 | 9.7058579E-04 | -1.0367408E-04 | -1.4810355E-04 | 3.7964877E-05 | 1.1398645E-05 | -5.1141232E-06 | -1.5338201E-07 | 3.2746925E-07 | -3.3290055E-08 | -8.9049879E-09 | 1.9880145E-09 | 1.7067502E-11 | -3.4337789E-11 | 2.3614055E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
