# Projection system with a convex mirror in front, 20 lenses, f/2

- lens: US10451962B2/example-1
- source: US10451962B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 69.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 20 lenses,
which make a real image inside and then a second one on the display. A thin aspheric lens in front
of the mirror also protects it from dust. The half field angle is 69.8 degrees. 7 surfaces are
aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 130.9057 from surface 1.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 119), (0, 238), (0, 355.8).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -14.6389 | 0.5546 | 1.53158 / 55.08 |  |
| 2 | even asphere | 30.7593 | 0.9244 | air |  |
| 3 | even asphere | 12.1698 | -0.9244 | mirror |  |
| 4 | even asphere | 30.7593 | -0.5546 | 1.53158 / 55.08 |  |
| 5 | even asphere | -14.6389 | -7.3702 | air |  |
| 6 | sphere | 2.4855 | -0.2404 | 1.76182 / 26.52 |  |
| 7 | sphere | 11.613 | -0.2601 | air |  |
| 8 | sphere | 6.3363 | -1.4369 | 1.72916 / 54.68 |  |
| 9 | sphere | 3.7288 | -0.0371 | air |  |
| 10 | sphere | 20.8462 | -1.133 | 1.89286 / 20.36 |  |
| 11 | sphere | 5.3954 | -0.1161 | air |  |
| 12 | sphere | -13.3618 | -2.2204 | 1.62041 / 60.29 |  |
| 13 | sphere | 6.6564 | -0.2494 | 1.84666 / 23.78 |  |
| 14 | sphere | -8.5232 | -1.8261 | 1.497 / 81.61 |  |
| 15 | sphere | 10.6704 | -8.4665 | air |  |
| 16 | even asphere | -6.0986 | -1.0171 | 1.51007 / 56.24 |  |
| 17 | even asphere | -7.0537 | -0.2772 | air |  |
| 18 | sphere | -10.6663 | -1.858 | 1.8 / 29.84 |  |
| 19 | sphere | -105.4092 | -0.0368 | air |  |
| 20 | sphere | -5.8428 | -2.7735 | 1.804 / 46.58 |  |
| 21 | sphere | -8.5326 | -2.4413 | air |  |
| 22 | sphere | 13.2254 | -0.2773 | 1.58913 / 61.13 |  |
| 23 | sphere | -5.4722 | -1.464 | air |  |
| 24 | sphere | 9.0034 | -0.2772 | 1.62041 / 60.29 |  |
| 25 | sphere | -9.2385 | -2.6276 | air |  |
| 26 | sphere | -53.6287 | -3.1434 | 1.801 / 34.97 |  |
| 27 | sphere | 7.9801 | -2.3462 | air |  |
| 28 | sphere | -9.3083 | -2.7161 | 1.804 / 46.58 |  |
| 29 | sphere | 6.8617 | -0.2587 | 1.84666 / 23.78 |  |
| 30 | sphere | 56.8728 | -1.4528 | air |  |
| 31 | sphere | -3.2648 | -1.4792 | 1.80518 / 25.42 |  |
| 32 | sphere | -2.0373 | -1.5563 | air |  |
| 33 | sphere | infinity | -0.7394 | air | stop |
| 34 | sphere | 2.564 | -1.2624 | 1.74077 / 27.79 |  |
| 35 | sphere | -19.9752 | -1.0368 | 1.59282 / 68.62 |  |
| 36 | sphere | 4.1708 | -0.0368 | air |  |
| 37 | sphere | -173.9237 | -2.7734 | 1.497 / 81.61 |  |
| 38 | sphere | 5.0349 | -1.3616 | air |  |
| 39 | sphere | -8.2094 | -1.1219 | 1.6968 / 55.53 |  |
| 40 | sphere | -299.0762 | -2.6959 | air |  |
| 41 | sphere | infinity | -5.9721 | 1.51633 / 64.14 | plane plate |
| 42 | sphere | infinity | 0.000219386 | air |  |
| 43 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1.952892866462E-03 | -4.721092409151E-05 | -4.014096749273E-05 | 2.246654051397E-06 | 4.184313817429E-07 | -3.935711550851E-08 | -1.146586607095E-09 | 2.891116064302E-10 | -9.065711682694E-12 | -7.616964381773E-13 | 4.923046176854E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -3.70589455906E-03 | 1.336416545388E-03 | -3.718431994532E-05 | -3.804903125822E-05 | 3.539327825309E-06 | 4.135721658561E-07 | -6.019861179852E-08 | -8.942105051384E-10 | 3.44731820827E-10 | -7.122618153849E-12 | -2.764211747867E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0.656351255 | 6.230043364751E-03 | -7.373362384681E-03 | 3.353180968021E-03 | -5.248809987518E-04 | -1.583717069747E-04 | 6.720713938103E-05 | -1.795319069761E-06 | -2.532762309778E-06 | 2.986335129256E-07 | 4.167956409729E-08 | -8.824570837261E-09 | -1.953560546281E-10 | 1.225861104823E-10 | -2.88535686312E-12 | -8.412003312067E-13 | 4.055382323331E-14 | 2.297302522124E-15 | -1.467727223475E-16 |
| 4 | 0 | 0 | -3.70589455906E-03 | 1.336416545388E-03 | -3.718431994532E-05 | -3.804903125822E-05 | 3.539327825309E-06 | 4.135721658561E-07 | -6.019861179852E-08 | -8.942105051384E-10 | 3.44731820827E-10 | -7.122618153849E-12 | -2.764211747867E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 1.952892866462E-03 | -4.721092409151E-05 | -4.014096749273E-05 | 2.246654051397E-06 | 4.184313817429E-07 | -3.935711550851E-08 | -1.146586607095E-09 | 2.891116064302E-10 | -9.065711682694E-12 | -7.616964381773E-13 | 4.923046176854E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | -1.567777320994E-02 | 7.260073873654E-03 | -1.119004943253E-03 | 6.577630265473E-04 | -1.032188747069E-04 | -4.930196521763E-05 | 3.88679227971E-05 | -2.038477913547E-06 | -3.802025780594E-06 | 4.353717744411E-07 | 1.941568340131E-07 | -2.587035302578E-08 | -5.655764532252E-09 | 7.915033431577E-10 | 8.834501444004E-11 | -1.255296263307E-11 | -5.709253894906E-13 | 8.129967228424E-14 |
| 17 | 0 | -2.574310543214E-02 | 1.52319972857E-02 | -6.352916698599E-03 | 1.705784128524E-03 | 5.64142121818E-04 | -3.339255513596E-04 | 1.553167855719E-05 | 1.792764831303E-05 | -3.350362722548E-06 | -2.713213692898E-07 | 1.430016833784E-07 | -7.137082941975E-09 | -2.533050602584E-09 | 2.940283886558E-10 | 1.577382799461E-11 | -3.190970229536E-12 | 1.377962995732E-14 | 8.066975670716E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 |
| image | distance of the paraxial image from surface 40, with the glass plates counted as air (thickness divided by index) |  | 6.63 | mm | 0.02 | printed | Table 2, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light from the screen meets the system in the order of the table. The patent counts distances
  before the mirror as negative. Here all signs of radii, distances and aspheric terms are reversed,
  so that the light starts in the positive direction, as usual.
- The patent writes KA where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The light passes the front lens twice: surfaces 1 and 2 before the mirror are surfaces 5 and 4
  behind it.
- The light makes a real image inside the system. A usual sign rule makes the focal length negative.
  The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
