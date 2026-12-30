# Lithography lens without mirrors for 193 nm, NA 0.9

- lens: US7154676B2/table-5
- source: US7154676B2
- example: Table 5, FIG. 3, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.9
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a very high aperture
for a lens in air. It has 30 lenses and plates of quartz glass and one of calcium fluoride near the
wafer, and 10 surfaces are aspheric. The beam is narrow at only one place, which keeps the lens
short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.560289 and CaF2 1.501436. The gas
  between the lenses has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.225.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.1 | L710 |  |
| 2 | infinity | 8 | SiO2 |  |
| 3 | 214.374691678 | 6.768422494 | HE193 |  |
| 4 | 678.966348965 | 8 | SiO2 | asphere |
| 5 | 295.639011035 | 37.169733715 | HE193 |  |
| 6 | -111.652837331 | 16.192909187 | SiO2 |  |
| 7 | 1435.34689663 | 2.614024194 | HE193 | asphere |
| 8 | 1427.38107699 | 41.812512207 | SiO2 |  |
| 9 | -207.640254189 | 0.7 | HE193 |  |
| 10 | 584.088602595 | 42.576490437 | SiO2 | asphere |
| 11 | -481.678249044 | 0.7 | HE193 |  |
| 12 | 406.807321876 | 35.706452882 | SiO2 |  |
| 13 | -5625.70089316 | 0.7 | HE193 |  |
| 14 | 298.176737082 | 79.446714434 | SiO2 |  |
| 15 | -13921.627398 | 3.719595268 | HE193 |  |
| 16 | 448.349842071 | 28.279136919 | SiO2 |  |
| 17 | 1417.63166809 | 0.792030769 | HE193 |  |
| 18 | 223.937979671 | 14.944850216 | SiO2 |  |
| 19 | 146.318064199 | 3.170742365 | HE193 |  |
| 20 | 122.769528398 | 41.476354079 | SiO2 |  |
| 21 | 392.244315955 | 7.795170437 | HE193 |  |
| 22 | 704.124769671 | 12.864149054 | SiO2 |  |
| 23 | 206.226483591 | 41.697630229 | HE193 | asphere |
| 24 | -136.542261472 | 8 | SiO2 |  |
| 25 | 188.27610092 | 34.851670699 | HE193 |  |
| 26 | -266.296401208 | 11.33753704 | SiO2 |  |
| 27 | 828.502027259 | 27.47255448 | HE193 |  |
| 28 | -188.039957784 | 10.04880363 | SiO2 |  |
| 29 | -286.338776941 | 11.364281707 | HE193 |  |
| 30 | -195.263210167 | 27.977992639 | SiO2 |  |
| 31 | -210.425554231 | 2.668847644 | HE193 | asphere |
| 32 | -359.454820504 | 33.263873624 | SiO2 |  |
| 33 | -179.268898245 | 19.520108899 | HE193 |  |
| 34 | 301.090725759 | 12 | SiO2 |  |
| 35 | 210.449149431 | 31.394452961 | HE193 |  |
| 36 | 708.827802225 | 12 | SiO2 | asphere |
| 37 | 368.041113973 | 9.97270133 | HE193 |  |
| 38 | 399.107567619 | 44.538775677 | SiO2 |  |
| 39 | -764.04554926 | 0.7 | HE193 |  |
| 40 | 551.14502904 | 48.906287759 | SiO2 |  |
| 41 | -510.329983328 | 33.432166582 | HE193 | asphere |
| 42 | -234.804925584 | 15 | SiO2 |  |
| 43 | -435.743783861 | 24.03904439 | HE193 |  |
| 44 | infinity | 1.8 | HE193 | diaphragm |
| 45 | 548.700219435 | 15 | SiO2 | asphere |
| 46 | 301.44527719 | 13.491008474 | HE193 |  |
| 47 | 366.662373729 | 87.073931844 | SiO2 |  |
| 48 | -550.992057843 | 0.7 | HE193 | asphere |
| 49 | 470.272792479 | 71.690763514 | SiO2 |  |
| 50 | -524.235839398 | 0.7 | HE193 | asphere |
| 51 | 143.906521816 | 40.003798335 | SiO2 |  |
| 52 | 189.600309947 | 1.071971036 | HE193 |  |
| 53 | 144.836316227 | 31.828068261 | SiO2 |  |
| 54 | 218.443210665 | 0.7 | HE193 |  |
| 55 | 190.712173887 | 25.768276703 | SiO2 |  |
| 56 | 370.701088466 | 9.564358749 | HE193 |  |
| 57 | 807.447019199 | 15.74913069 | SiO2 |  |
| 58 | 171.924005396 | 7.148775604 | HE193 |  |
| 59 | 181.279659482 | 24.378394256 | CaF2 |  |
| 60 | 1752.92512572 | 3.615508978 | L710 |  |
| 61 | infinity | 3 | SiO2 |  |
| 62 | infinity | 8 | L710 |  |

SiO2 is fused silica with the index 1.560289; CaF2 is calcium fluoride with the index 1.501436. L710
is air with the index 0.999982. HE193 is helium with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.89471885E-07 | -6.02710229E-12 | 1.53417903E-16 | -2.42817642E-20 | 5.70562716E-24 | -7.46671442E-28 | 4.25930704E-32 |
| 7 | 0 | 3.66131696E-09 | -1.30949841E-13 | 1.06295513E-16 | -9.94272982E-21 | 3.83041775E-25 | 2.71682194E-30 | -5.66222517E-34 |
| 10 | 0 | -5.39079178E-10 | 1.65472968E-13 | -1.48200988E-18 | -4.26542196E-22 | 2.2337501E-26 | -4.68780777E-31 | 2.49086051E-36 |
| 23 | 0 | 1.12693938E-07 | 3.1249846E-12 | 1.69981511E-16 | 3.48067953E-20 | -5.03222312E-24 | 8.68868128E-28 | -3.88286424E-32 |
| 31 | 0 | 7.59066257E-09 | -5.13712565E-13 | -1.12360493E-17 | -1.78576425E-21 | 9.58992339E-26 | -6.7338157E-30 | 0 |
| 36 | 0 | 1.25923077E-09 | -2.53075485E-14 | 3.04931813E-18 | -1.11476591E-22 | -2.12954081E-27 | 3.80719952E-31 | -1.32616533E-35 |
| 41 | 0 | 8.47964979E-10 | 1.31624211E-14 | -6.67941632E-19 | -2.85032922E-23 | 9.45648624E-28 | 3.12077825E-33 | 0 |
| 45 | 0 | -3.98398365E-09 | -8.63014001E-15 | 1.08554002E-18 | 3.83549756E-25 | 4.90933881E-28 | 5.51369375E-33 | -2.09514835E-37 |
| 48 | 0 | -2.57047835E-11 | 2.34238635E-14 | 2.59035963E-19 | 2.27193081E-24 | 5.82554954E-29 | 4.60561363E-33 | -4.21140368E-38 |
| 50 | 0 | 4.01128359E-10 | 2.65597086E-15 | 6.44693849E-20 | 4.81837039E-24 | 1.01089127E-28 | -5.9848222E-33 | 1.07932955E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.9 |  | 0.009 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The whole length from reticle to wafer is 1250.00 mm, as printed.
- Aperture: the numerical aperture 0.9 at the image is printed. The one at the object is this times
  the magnification.
- Field: the field size of 10.5 x 26 mm is printed. This is half its diagonal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
