# Lithography lens for 193 nm, NA 0.75, 1 aspheric surface

- lens: US7154677B2/table-1
- source: US7154677B2
- example: Table 1, FIG. 2, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 29 lenses and a flat plate in front of the wafer, 6 of them of calcium
fluoride to keep the colors together. The aspheric surfaces sit where the beam is narrow or where
the lenses are small, because small aspheric surfaces are easier to make and to test.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.56028895 and CaF2 1.501436. The gas
  between the lenses has an index of its own in the table: HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.2885 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -143.20731 | 6 | SiO2 |  |
| 2 | 599.77254 | 7.637 | HE193 |  |
| 3 | -3259.25331 | 17.8056 | SiO2 |  |
| 4 | -215.68976 | 0.75 | HE193 |  |
| 5 | 6352.48088 | 21.0301 | SiO2 |  |
| 6 | -222.9776 | 0.75 | HE193 |  |
| 7 | 375.05253 | 22.116 | SiO2 |  |
| 8 | -496.09705 | 0.75 | HE193 |  |
| 9 | 191.46102 | 26.2629 | SiO2 |  |
| 10 | -1207.32624 | 0.75 | HE193 |  |
| 11 | 180.94629 | 15.5881 | SiO2 |  |
| 12 | 100.48825 | 25.3787 | HE193 |  |
| 13 | -3031.88082 | 6 | SiO2 |  |
| 14 | 122.14071 | 23.8679 | HE193 |  |
| 15 | -295.91467 | 9.3246 | SiO2 |  |
| 16 | -187.69852 | 0.75 | HE193 |  |
| 17 | -199.96963 | 6 | SiO2 |  |
| 18 | 184.23629 | 33.9482 | HE193 |  |
| 19 | -112.01095 | 6 | SiO2 |  |
| 20 | -684.63799 | 12.5079 | HE193 | asphere |
| 21 | -225.51622 | 18.6069 | SiO2 |  |
| 22 | -137.30628 | 0.75 | HE193 |  |
| 23 | 5312.93388 | 38.3345 | SiO2 |  |
| 24 | -178.79712 | 0.75 | HE193 |  |
| 25 | 344.71979 | 39.8511 | SiO2 |  |
| 26 | -397.29552 | 0.75 | HE193 |  |
| 27 | 165.51327 | 39.6778 | CaF2 |  |
| 28 | 7755.0954 | 0.75 | HE193 |  |
| 29 | 195.28524 | 23.8921 | SiO2 |  |
| 30 | 119.99272 | 32.273 | HE193 |  |
| 31 | -452.93918 | 6 | SiO2 |  |
| 32 | 287.33119 | 20.782 | HE193 |  |
| 33 | -218.82578 | 6 | SiO2 |  |
| 34 | 166.44429 | 40.5757 | HE193 |  |
| 35 | -103.90786 | 6.4932 | SiO2 |  |
| 36 | 5916.68891 | 13.3336 | HE193 |  |
| 37 | -344.93456 | 19.8584 | CaF2 |  |
| 38 | -165.11801 | 0.75 | HE193 |  |
| 39 | -11871.72431 | 38.5095 | CaF2 |  |
| 40 | -174.34079 | 0.75 | HE193 |  |
| 41 | 586.98079 | 31.6915 | CaF2 |  |
| 42 | -414.20537 | 0.75 | HE193 |  |
| 43 | infinity | 3.6849 | HE193 |  |
| 44 | infinity | 0 | HE193 | diaphragm |
| 45 | infinity | 1.2566 | HE193 |  |
| 46 | 284.64742 | 45.767 | CaF2 |  |
| 47 | -414.78783 | 17.9539 | HE193 |  |
| 48 | -234.72451 | 14.5097 | SiO2 |  |
| 49 | -593.08647 | 14.773 | HE193 |  |
| 50 | -323.13567 | 42.1874 | SiO2 |  |
| 51 | -229.06128 | 0.75 | HE193 |  |
| 52 | 180.27184 | 31.4105 | SiO2 |  |
| 53 | 652.02194 | 0.75 | HE193 |  |
| 54 | 143.20049 | 28.2444 | SiO2 |  |
| 55 | 383.51531 | 14.7177 | HE193 |  |
| 56 | -2122.47818 | 14.114 | SiO2 |  |
| 57 | 312.60012 | 1.3119 | HE193 |  |
| 58 | 111.92162 | 46.5147 | SiO2 |  |
| 59 | 53.69539 | 2.2604 | HE193 |  |
| 60 | 51.14657 | 27.3776 | CaF2 |  |
| 61 | 492.53747 | 3.7815 | HE193 |  |
| 62 | infinity | 3 | SiO2 |  |
| 63 | infinity | 12 | air |  |

SiO2 is fused silica with the index 1.56028895; CaF2 is calcium fluoride with the index 1.501436.
HE193 is helium with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 6.1839643E-09 | -1.1347761E-12 | 3.2783915E-17 | -2.2000186E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the constant C3 of the aspheric surface as 0.32783915E-15 and C4 as
  -022000186E-20, without a decimal point. With C3 = 0.32783915E-16 the path difference on the axis
  falls from 5 waves to 0.06, so this value is used.
- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 32 mm gives the printed length of 1000 mm from mask to wafer.
- The index of the glass is not printed. The usual values for this wavelength are used, and they
  give the right image.
- The gas between the lenses is helium. Its index is not printed; 0.999712 is the value other
  patents of the maker print, next to nitrogen as 1.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed diagonal of the image field is 28 mm. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
