# Miniature camera lens, 7 elements, 13 mm, f/1.9

- lens: US12461431B2/example-400
- source: US12461431B2
- example: Example 400, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 1.9
- half_field_deg: 22.8
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 13 mm at f/1.9, with a half field of 22.8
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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.47 | air |  |
| 2 | 4.389 | 1.824 | 1.58 / 60.7 | element 1, asphere |
| 3 | -11.768 | 0.037 | air | asphere |
| 4 | 8.213 | 0.407 | 1.61 / 25.6 | element 2, asphere |
| 5 | 3.168 | 0.319 | air | asphere |
| 6 | -30.654 | 1.164 | 1.53 / 55.7 | element 3, asphere |
| 7 | 22.977 | 0.207 | air | asphere |
| 8 | 3.152 | 0.314 | 1.61 / 25.6 | element 4, asphere |
| 9 | 3.338 | 0.171 | air | asphere |
| 10 | 33.462 | 0.793 | 1.67 / 19.2 | element 5, asphere |
| 11 | -44.015 | 0.873 | air | asphere |
| 12 | -5.763 | 0.308 | 1.61 / 25.6 | element 6, asphere |
| 13 | -6.453 | 1.246 | air | asphere |
| 14 | 7.085 | 0.526 | 1.54 / 55.9 | element 7, asphere |
| 15 | 4.756 | 4.147 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.470087278568E-04 | 2.336073870516E-04 | -9.043849866572E-05 | 9.469141767629E-07 | 1.31825563329E-05 | -5.214919568053E-06 | 1.035428512075E-06 | -1.254294064517E-07 | 9.73900379817E-09 | -4.82503539217E-10 | 1.454345644927E-11 | -2.383329845138E-13 | 1.582115194946E-15 |
| 3 | 0 | 8.730372434998E-03 | -4.529635953748E-05 | 2.779723724979E-04 | -1.695075675591E-04 | 4.240975389043E-05 | -6.660584368225E-06 | 7.623603722654E-07 | -6.673718560721E-08 | 4.338873423408E-09 | -1.960158290572E-10 | 5.678363798775E-12 | -9.368486174124E-14 | 6.654706084941E-16 |
| 4 | 0 | -1.666305290958E-02 | 1.526889245091E-03 | 2.026888112357E-03 | -1.200298576046E-03 | 3.475871447248E-04 | -6.382961037022E-05 | 8.018452920721E-06 | -7.077003063467E-07 | 4.385221062242E-08 | -1.861661916111E-09 | 5.130518902087E-11 | -8.226591824018E-13 | 5.800578028702E-15 |
| 5 | 0 | -1.890226054732E-02 | -3.423352192844E-03 | 8.92988389534E-03 | -7.473560353626E-03 | 4.057961415148E-03 | -1.548408694828E-03 | 4.220949027986E-04 | -8.242973097349E-05 | 1.143017372716E-05 | -1.097804000121E-06 | 6.937865006096E-08 | -2.593259255204E-09 | 4.341100155628E-11 |
| 6 | 0 | 2.4927950071E-02 | -1.652088393812E-03 | -1.320824838282E-03 | 9.551941949744E-04 | -2.978285471467E-04 | 5.260189912418E-05 | -5.696151417379E-06 | 3.921674501102E-07 | -1.748011821941E-08 | 5.028088181907E-10 | -9.015027352371E-12 | 9.16851855253E-14 | -4.041869215367E-16 |
| 7 | 0 | -5.185892717644E-02 | 6.139617562347E-02 | -4.293439640585E-02 | 2.179794500806E-02 | -8.313838104444E-03 | 2.367106720071E-03 | -4.965198927239E-04 | 7.548207213873E-05 | -8.125043555735E-06 | 5.973716925188E-07 | -2.826567546183E-08 | 7.695756213827E-10 | -9.10561044458E-12 |
| 8 | 0 | -9.456778661775E-02 | 3.901561172286E-02 | -9.519816160461E-03 | -1.11276932076E-03 | 1.678719497332E-03 | -6.103328480788E-04 | 1.272406146634E-04 | -1.714182124175E-05 | 1.533893383492E-06 | -9.026525839786E-08 | 3.346313862195E-09 | -7.0679475558E-11 | 6.473769620424E-13 |
| 9 | 0 | -1.073633578556E-02 | -2.430088541433E-02 | 1.775445335377E-02 | -5.912166348664E-03 | 1.006711230283E-03 | -6.531449986598E-05 | 9.495958562851E-06 | -1.026168636796E-05 | 3.681240035752E-06 | -6.656169054888E-07 | 6.798623780276E-08 | -3.777076723135E-09 | 8.946466563091E-11 |
| 10 | 0 | 3.669617880946E-02 | -2.326339786308E-02 | 1.661611747959E-02 | -1.617407445325E-02 | 1.47077656162E-02 | -9.111989242078E-03 | 3.765645821592E-03 | -1.062529601387E-03 | 2.065247444781E-04 | -2.726870031826E-05 | 2.338312736538E-06 | -1.174798227126E-07 | 2.62375479586E-09 |
| 11 | 0 | -4.222758702054E-04 | 1.538808062232E-02 | -3.426692532468E-02 | 4.464357239865E-02 | -3.795886756093E-02 | 2.236709005125E-02 | -9.393880736338E-03 | 2.834388032047E-03 | -6.097684872316E-04 | 9.126923030454E-05 | -9.031931966662E-06 | 5.313037483609E-07 | -1.407112986132E-08 |
| 12 | 0 | 4.881287722714E-03 | -1.204373521411E-03 | 4.700900988382E-03 | -3.846708205356E-03 | 1.599176250658E-03 | -4.472303281736E-04 | 8.720261975541E-05 | -1.159147848985E-05 | 1.019174562726E-06 | -5.765460340674E-08 | 2.009640515334E-09 | -3.923544345462E-11 | 3.28415333426E-13 |
| 13 | 0 | -2.700996119704E-03 | 6.904287787594E-03 | -6.38704111348E-04 | -9.838333160665E-04 | 5.984670531154E-04 | -2.239494940245E-04 | 5.524346034655E-05 | -6.790154052851E-06 | -3.651845796665E-07 | 2.806845739273E-07 | -4.543906159936E-08 | 3.450292496718E-09 | -1.05506353732E-10 |
| 14 | 0 | -3.726844439966E-02 | 5.00123326168E-03 | 1.359969789028E-03 | -1.813023426526E-03 | 9.737420517228E-04 | -3.35885132342E-04 | 7.946772827826E-05 | -1.31316647178E-05 | 1.515819827029E-06 | -1.201378657452E-07 | 6.254606327063E-09 | -1.933888474418E-10 | 2.699163096072E-12 |
| 15 | 0 | -3.791303539634E-02 | 6.369229106371E-03 | -3.832216710047E-04 | -5.464344492673E-04 | 3.488028534903E-04 | -1.225753949021E-04 | 2.876147057332E-05 | -4.700092756517E-06 | 5.378158136381E-07 | -4.232246603246E-08 | 2.184235037907E-09 | -6.660336008069E-11 | 9.099839886104E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.195 | printed | lens table of Example 400 in text.md |
| f_e1 | focal length of element 1 |  | 5.695 | mm | 0.285 | printed | lens table of Example 400 in text.md |
| f_e2 | focal length of element 2 |  | -8.6 | mm | 0.43 | printed | lens table of Example 400 in text.md |
| f_e3 | focal length of element 3 |  | -24.292 | mm | 1.215 | printed | lens table of Example 400 in text.md |
| f_e4 | focal length of element 4 |  | 55.624 | mm | 3.868 | printed | lens table of Example 400 in text.md |
| f_e5 | focal length of element 5 |  | 28.196 | mm | 1.41 | printed | lens table of Example 400 in text.md |
| f_e6 | focal length of element 6 |  | -105.03 | mm | 13.789 | printed | lens table of Example 400 in text.md |
| f_e7 | focal length of element 7 |  | -28.785 | mm | 1.439 | printed | lens table of Example 400 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
