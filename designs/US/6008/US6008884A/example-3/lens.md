# US6008884A, example 3: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-3
- source: US6008884A
- example: Working example 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 29 lenses are of fused silica
and 4 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -444.41905 | 18 | 1.50839 |  |
| 2 | 263.95589 | 3.115278 | air |  |
| 3 | 306.3071 | 25.595388 | 1.50839 | asphere |
| 4 | -353.72876 | 0.5 | air |  |
| 5 | 401.53161 | 22.629592 | 1.50839 |  |
| 6 | -458.32974 | 0.5 | air |  |
| 7 | 260.42411 | 22.384483 | 1.50839 |  |
| 8 | -1332.14165 | 0.5 | air |  |
| 9 | 201.56696 | 29.172376 | 1.50839 |  |
| 10 | 123.44572 | 17.498236 | air |  |
| 11 | 391.40156 | 13 | 1.50839 |  |
| 12 | 148.8302 | 19.339575 | air |  |
| 13 | -756.3594 | 13 | 1.50839 |  |
| 14 | 199.64333 | 21.8833 | air |  |
| 15 | -251.99565 | 13 | 1.50839 |  |
| 16 | 457.35347 | 30.933422 | air | asphere |
| 17 | -130.24344 | 13 | 1.50839 |  |
| 18 | -920.27012 | 12.350072 | air |  |
| 19 | -409.12942 | 25.374524 | 1.50839 |  |
| 20 | -188.90615 | 1.181273 | air |  |
| 21 | -1424.75959 | 34.047906 | 1.50839 |  |
| 22 | -253.26753 | 0.5 | air |  |
| 23 | -17379.22377 | 39.132597 | 1.50839 |  |
| 24 | -300 | 0.5 | air |  |
| 25 | 606.80606 | 39.230416 | 1.50839 |  |
| 26 | -600 | 0.5 | air |  |
| 27 | 354.99225 | 38.635587 | 1.50839 |  |
| 28 | -2087.99596 | 2.226818 | air |  |
| 29 | 207.60159 | 35.002784 | 1.50839 |  |
| 30 | 675.59635 | 18.256602 | air |  |
| 31 | 1287.2908 | 14.110578 | 1.50839 |  |
| 32 | 150.4236 | 33.005885 | air |  |
| 33 | -2376.89219 | 13.177083 | 1.50839 |  |
| 34 | 157.03647 | 46.068055 | air | asphere |
| 35 | -155.91252 | 13.177083 | 1.50839 |  |
| 36 | -866.58591 | 27.490041 | air |  |
| 37 | -153.16663 | 20.801532 | 1.50839 |  |
| 38 | -8493.66686 | 16.758746 | air |  |
| 39 | -660.86379 | 25.875 | 1.50839 | asphere |
| 40 | -205.11225 | 2.17687 | air |  |
| 41 | infinity | 12.65 | air | stop |
| 42 | 4630.94239 | 41.802177 | 1.50839 |  |
| 43 | -296.67705 | 0.612232 | air |  |
| 44 | 450.13834 | 49.37387 | 1.50839 |  |
| 45 | -448.11047 | 18.090639 | air |  |
| 46 | -280.56579 | 21.961806 | 1.50839 |  |
| 47 | -400 | 4.069219 | air |  |
| 48 | 387.42237 | 34.838224 | 1.50839 |  |
| 49 | 2500 | 4.694122 | air |  |
| 50 | 273.67184 | 35.838683 | 1.50839 |  |
| 51 | 1255.46173 | 0.539463 | air |  |
| 52 | 161 | 35.91989 | 1.50839 |  |
| 53 | 325.1163 | 0.5 | air |  |
| 54 | 144.9117 | 30.06941 | 1.50839 |  |
| 55 | 293.52341 | 9.245852 | air |  |
| 56 | 550 | 13 | 1.50839 |  |
| 57 | 88.42714 | 26.801733 | air |  |
| 58 | 86.53412 | 61.790454 | 1.50839 |  |
| 59 | 498.55162 | 14.571124 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.651961 | 2.88809E-09 | -1.42241E-13 | 1.38026E-17 | -2.60214E-21 | 1.63779E-25 | 1.12908E-29 | -9.64063E-34 |
| 16 | -2.416851 | -2.03332E-09 | -6.3943E-13 | -1.55725E-17 | -4.89171E-23 | 0 | 0 | 0 |
| 34 | 0.129246 | -7.29364E-09 | -5.86956E-13 | -2.60844E-17 | -2.84984E-22 | 0 | 0 | 0 |
| 39 | 2.269617 | -1.13325E-09 | 1.35572E-14 | -1.15763E-18 | 1.01617E-22 | 1.88022E-28 | -2.78178E-31 | 8.71254E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 14.571124 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the conic constant of surface 34 is printed as -0.129246. With it the light on the axis
  misses the focus by up to 0.6 mm. With +0.129246 all light meets within 0.0007 mm, so the minus
  sign is a mistake.
- Misprint: the thickness of surface 42 is printed as 0.000000. The printed length from object to
  image, 1200 mm, gives 41.802177. With it the paraxial image lies at the printed 14.571124 and the
  magnification is 0.250000.
- Length from object to image: printed 1200 mm, sum of the table 1200.000 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
