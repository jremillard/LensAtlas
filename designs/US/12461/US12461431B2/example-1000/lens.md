# Miniature camera lens, 7 elements, 12.14 mm, f/1.8

- lens: US12461431B2/example-1000
- source: US12461431B2
- example: Example 1000, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.14
- f_number: 1.8
- half_field_deg: 24.4
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12.14 mm at f/1.8, with a half field of 24.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.065 | 0.394 | 1.67 / 19.2 | element 1, asphere |
| 2 | 3.816 | 0.055 | air | asphere |
| 3 | 4.097 | 2.814 | 1.53 / 55.7 | element 2, asphere |
| 4 | 6.833 | 0.534 | air | asphere |
| 5 | 3.443 | 0.328 | 1.61 / 25.6 | element 3, asphere |
| 6 | 2.749 | 0.083 | air | asphere |
| 7 | 3.557 | 0.92 | 1.53 / 55.7 | element 4, asphere |
| 8 | 6.834 | 1.333 | air | asphere |
| 9 | -2.696 | 0.393 | 1.66 / 20.4 | element 5, asphere |
| 10 | -3.011 | 0.037 | air | asphere |
| 11 | 22.703 | 0.655 | 1.57 / 37.4 | element 6, asphere |
| 12 | -141.675 | 0.036 | air | asphere |
| 13 | 5.752 | 0.553 | 1.54 / 55.9 | element 7, asphere |
| 14 | 3.712 | 3.927 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.392673034912E-02 | -1.653949097393E-02 | 9.939414678413E-03 | -3.832887662786E-03 | 9.791954784174E-04 | -1.660734407778E-04 | 1.744486587153E-05 | -7.651232151899E-07 | -6.904889407272E-08 | 1.465652744219E-08 | -1.203344044649E-09 | 5.542136542251E-11 | -1.405470538453E-12 | 1.535780409197E-14 |
| 2 | 0 | 8.341076363864E-02 | -9.640171105744E-02 | 6.545990630863E-02 | -2.987513361733E-02 | 9.739228567755E-03 | -2.340760456057E-03 | 4.193116320448E-04 | -5.593044912002E-05 | 5.504040131913E-06 | -3.924344704705E-07 | 1.964351363556E-08 | -6.527814862877E-10 | 1.290417083043E-11 | -1.146430618274E-13 |
| 3 | 0 | 7.960990141275E-02 | -8.852869101942E-02 | 5.874561774688E-02 | -2.63204560263E-02 | 8.493803763989E-03 | -2.035089189284E-03 | 3.649233742465E-04 | -4.877982210853E-05 | 4.805658145786E-06 | -3.422216329237E-07 | 1.705697930362E-08 | -5.624598100284E-10 | 1.09926760676E-11 | -9.619573889191E-14 |
| 4 | 0 | -5.236952470117E-03 | -8.589555924579E-03 | 7.055291896101E-03 | -3.879547747906E-03 | 1.525201173606E-03 | -4.328164499381E-04 | 8.977647152238E-05 | -1.368956573706E-05 | 1.528198899936E-06 | -1.229826780906E-07 | 6.920175789408E-09 | -2.574476193039E-10 | 5.670507459773E-12 | -5.583040664879E-14 |
| 5 | 0 | 7.898559276112E-03 | -5.748924722885E-02 | 5.543906848009E-02 | -3.489316190774E-02 | 1.497639050521E-02 | -4.469011597597E-03 | 9.454527339683E-04 | -1.435153869809E-04 | 1.565807271271E-05 | -1.215502843488E-06 | 6.542768808912E-08 | -2.319477577624E-09 | 4.869878954543E-11 | -4.589067289355E-13 |
| 6 | 0 | 2.324418278578E-02 | -8.853374020909E-02 | 5.039434542977E-02 | 9.324038131283E-03 | -3.063859088032E-02 | 2.080249850262E-02 | -8.017418076263E-03 | 2.021517306861E-03 | -3.490978794864E-04 | 4.172371908765E-05 | -3.402387076427E-06 | 1.810701480624E-07 | -5.680560977658E-09 | 7.983459520423E-11 |
| 7 | 0 | 9.747350621353E-03 | -2.143081321667E-02 | -3.574251443419E-02 | 8.379116068115E-02 | -7.495258344523E-02 | 3.940919648201E-02 | -1.364978011843E-02 | 3.263189305196E-03 | -5.48065710651E-04 | 6.457243108445E-05 | -5.227506538246E-06 | 2.769947493214E-07 | -8.651226284243E-09 | 1.207437886528E-10 |
| 8 | 0 | -4.298453832841E-03 | 1.461801229682E-02 | -2.564601198034E-02 | 3.020238074673E-02 | -2.338836483502E-02 | 1.253859801861E-02 | -4.829894003187E-03 | 1.359586736959E-03 | -2.798597151298E-04 | 4.154623578069E-05 | -4.31226436761E-06 | 2.954591635601E-07 | -1.194811865145E-08 | 2.150899768052E-10 |
| 9 | 0 | 1.826261314229E-02 | 1.369271843367E-02 | 5.051740643368E-03 | -3.069929941228E-02 | 3.816566265659E-02 | -2.688043182907E-02 | 1.235128007504E-02 | -3.89043504291E-03 | 8.547736267134E-04 | -1.307046673656E-04 | 1.361449543309E-05 | -9.196475257874E-07 | 3.626646222022E-08 | -6.329979093134E-10 |
| 10 | 0 | -6.00582775463E-02 | 1.803425617666E-01 | -2.334817648793E-01 | 1.977771531538E-01 | -1.147852320315E-01 | 4.676704376661E-02 | -1.353122432513E-02 | 2.772713865085E-03 | -3.942132564541E-04 | 3.695090829266E-05 | -2.005915134638E-06 | 3.527267814229E-08 | 1.963288439161E-09 | -8.622348142445E-11 |
| 11 | 0 | -8.781933152764E-02 | 1.97327456077E-01 | -2.820999478199E-01 | 2.571985676558E-01 | -1.617172696259E-01 | 7.314186497845E-02 | -2.434778250127E-02 | 6.017071464383E-03 | -1.100090954724E-03 | 1.464369381393E-04 | -1.374697207678E-05 | 8.59278154551E-07 | -3.198466559809E-08 | 5.347925089576E-10 |
| 12 | 0 | -6.906751252872E-02 | 1.310204527521E-01 | -1.809304996474E-01 | 1.485137037566E-01 | -8.01450945445E-02 | 3.02400013448E-02 | -8.286506086533E-03 | 1.684843532359E-03 | -2.557628664787E-04 | 2.869600387055E-05 | -2.310152972188E-06 | 1.259225402569E-07 | -4.147561726351E-09 | 6.209769529097E-11 |
| 13 | 0 | -1.351085328095E-01 | 1.530997604171E-01 | -1.800240049076E-01 | 1.40135447048E-01 | -7.252508137667E-02 | 2.594247846833E-02 | -6.597786120591E-03 | 1.212602647362E-03 | -1.617327768795E-04 | 1.551160764032E-05 | -1.041991540693E-06 | 4.647917587004E-08 | -1.2347081783E-09 | 1.475920258414E-11 |
| 14 | 0 | -7.592907469286E-02 | 3.380603954429E-02 | -2.056764458004E-02 | 1.180082538454E-02 | -5.193403569989E-03 | 1.656299916181E-03 | -3.811177870683E-04 | 6.345177039517E-05 | -7.625242301346E-06 | 6.531542405316E-07 | -3.877163336872E-08 | 1.510311252076E-09 | -3.457540515535E-11 | 3.505991495856E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.14 | mm | 0.182 | printed | lens table of Example 1000 in text.md |
| f_e1 | focal length of element 1 |  | -254.547 | mm | 80.993 | printed | lens table of Example 1000 in text.md |
| f_e2 | focal length of element 2 |  | 14.031 | mm | 0.702 | printed | lens table of Example 1000 in text.md |
| f_e3 | focal length of element 3 |  | -26.878 | mm | 1.344 | printed | lens table of Example 1000 in text.md |
| f_e4 | focal length of element 4 |  | 12.593 | mm | 0.63 | printed | lens table of Example 1000 in text.md |
| f_e5 | focal length of element 5 |  | -77.415 | mm | 7.491 | printed | lens table of Example 1000 in text.md |
| f_e6 | focal length of element 6 |  | 34.384 | mm | 1.719 | printed | lens table of Example 1000 in text.md |
| f_e7 | focal length of element 7 |  | -21.2 | mm | 1.06 | printed | lens table of Example 1000 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
